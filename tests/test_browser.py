"""Serve dist from Apache at the path it was built for, with its .htaccess, and drive it in Chromium.

Needs apache2 (headers module), playwright and, optionally, AXE_PATH pointing at
axe.min.js for the accessibility checks. Run: python3 tests/test_browser.py
"""
import os,re,shutil,subprocess,sys,tempfile,time,unittest,urllib.request,urllib.error
from pathlib import Path
from urllib.parse import urlsplit,parse_qs
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parent.parent
MODS='/usr/lib/apache2/modules'
PORT=8137
HOST=f'http://localhost:{PORT}'
MOUNT=urlsplit(re.search('canonical" href="(.*?)"',(ROOT/'dist/index.html').read_text())[1]).path
BASE=HOST+MOUNT
PAGES=['','services/','how-it-works/','areas/','contact/','quote/','privacy/']
WIDTHS=[320,390,768,1024,1440]
def get(url):
    try:return urllib.request.urlopen(url)
    except urllib.error.HTTPError as e:return e
class Site(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp=Path(tempfile.mkdtemp());cls.tmp.chmod(0o755)
        web=cls.tmp/'web';shutil.copytree(ROOT/'dist',web/MOUNT.strip('/'),dirs_exist_ok=True)
        conf=cls.tmp/'httpd.conf'
        mods=['mpm_prefork','authz_core','dir','mime','rewrite','headers']
        conf.write_text('\n'.join(f'LoadModule {m}_module {MODS}/mod_{m}.so' for m in mods)+f'''
ServerName localhost
Listen {PORT}
PidFile {cls.tmp}/pid
ErrorLog {cls.tmp}/error.log
User www-data
Group www-data
TypesConfig /etc/mime.types
DocumentRoot {web}
DirectoryIndex index.html
<Directory {cls.tmp}>
Require all granted
AllowOverride All
</Directory>
''')
        cls.server=subprocess.Popen(['apache2','-DFOREGROUND','-f',str(conf)],start_new_session=True)
        for _ in range(50):
            try:urllib.request.urlopen(BASE);break
            except OSError:time.sleep(.1)
        cls.pw=sync_playwright().start()
        cls.browser=cls.pw.chromium.launch()
    @classmethod
    def tearDownClass(cls):
        cls.browser.close();cls.pw.stop();cls.server.terminate();cls.server.wait();shutil.rmtree(cls.tmp)
    def setUp(self):
        self.problems=[]
        self.context=self.browser.new_context(viewport={'width':1440,'height':900})
        self.page=self.context.new_page()
        self.watch(self.page)
    def tearDown(self):self.context.close()
    def watch(self,page):
        page.on('console',lambda m:m.type=='error' and self.problems.append(m.text))
        page.on('pageerror',lambda e:self.problems.append(str(e)))
        page.on('requestfailed',lambda r:self.problems.append('failed '+r.url))

    def test_pages_load_at_every_width_without_errors_or_overflow(self):
        for width in WIDTHS:
            self.page.set_viewport_size({'width':width,'height':900})
            for path in PAGES:
                with self.subTest(width=width,path=path):
                    self.assertEqual(self.page.goto(BASE+path,wait_until='networkidle').status,200)
                    self.assertLessEqual(self.page.evaluate('document.documentElement.scrollWidth-innerWidth'),0)
                    self.assertEqual(self.page.evaluate('[...document.images].filter(i=>!i.complete||!i.naturalWidth).length'),0)
                    self.assertTrue(self.page.title() and self.page.locator('meta[name=description]').get_attribute('content'))
        self.assertEqual(self.problems,[])
    def test_every_internal_link_resolves(self):
        links=set()
        for path in PAGES+['missing/page']:
            self.page.goto(BASE+path)
            links|=set(self.page.eval_on_selector_all('a[href]','a=>a.map(x=>x.href)'))
        links.discard(BASE+'missing/page#main')  # The 404 page's own skip link.
        for link in sorted(l for l in links if l.startswith(HOST)):
            with self.subTest(link=link):self.assertEqual(get(link.split('#')[0]).status,200)
        self.assertFalse([l for l in links if 'faraios' in l])
    def test_navigation_and_mobile_menu(self):
        for name,path in [('Services','services/'),('How it works','how-it-works/'),('Service areas','areas/'),('Contact','contact/'),('Home','')]:
            self.page.goto(BASE+'quote/');self.page.click(f'#links >> text="{name}"')
            self.assertEqual(self.page.url,BASE+path)
        self.page.set_viewport_size({'width':390,'height':800});self.page.goto(BASE)
        self.assertFalse(self.page.is_visible('#links'))
        self.page.click('#menu');self.assertTrue(self.page.is_visible('#links'))
        self.assertEqual(self.page.get_attribute('#menu','aria-expanded'),'true')
        self.page.keyboard.press('Escape');self.assertFalse(self.page.is_visible('#links'))
        self.page.click('#menu');self.page.click('#links >> text="Services"');self.assertEqual(self.page.url,BASE+'services/')
    def test_service_links_and_goal_picker(self):
        for i in range(4):
            self.page.goto(BASE);self.page.click(f'#clean{i}');self.page.wait_for_url(BASE+f'services/#clean{i}')
            self.page.click(f'#clean{i}');self.page.wait_for_url(BASE+f'quote/?service={i}')
            self.assertEqual(self.page.evaluate('document.querySelector("[name=service]").selectedIndex'),i)
            self.page.goto(BASE);self.page.select_option('#goal',str(i));self.page.click('#match button')
            self.page.wait_for_url(BASE+f'services/#clean{i}')
    def check_links(self,expected):
        """Both send links must carry exactly the message shown on the page."""
        shown=self.page.locator('#result pre').text_content()
        for line in expected:self.assertIn(line,shown)
        wa=urlsplit(self.page.get_attribute('#send-whatsapp','href'))
        self.assertEqual((wa.netloc,wa.path),('wa.me','/27603375800'))
        self.assertEqual(parse_qs(wa.query)['text'],[shown])
        mail=urlsplit(self.page.get_attribute('#send-email','href'))
        self.assertEqual((mail.scheme,mail.path),('mailto','pamellachaitezvi@gmail.com'))
        self.assertEqual(parse_qs(mail.query)['body'][0].replace('\r\n','\n'),shown)
        return shown
    def test_quote_form(self):
        self.page.goto(BASE+'quote/?service=1')
        submit=self.page.locator('main form [type=submit]')
        submit.click();self.assertFalse(self.page.is_visible('#result'),'empty form accepted')
        self.page.fill('[name=name]','Test & Person');self.page.fill('[name=size]','2 bedrooms #1')
        self.page.fill('[name=area]','   ');submit.click();self.assertFalse(self.page.is_visible('#result'),'blank area accepted')
        self.page.fill('[name=area]','Woodstock <b>x</b>')
        self.page.fill('[name=day]','2020-01-01');submit.click();self.assertFalse(self.page.is_visible('#result'),'past date accepted')
        self.page.fill('[name=day]','');submit.click()
        shown=self.check_links(['Service: Deep cleaning','Area: Woodstock <b>x</b>','Name: Test & Person','Property size: 2 bedrooms #1'])
        self.assertNotIn('Preferred date',shown)
        self.page.fill('[name=notes]','Oven');self.assertFalse(self.page.is_visible('#result'),'old message still shown after an edit')
        self.assertEqual(self.page.url,BASE+'quote/?service=1','details must stay out of the address bar')
    def test_contact_form(self):
        self.page.goto(BASE+'contact/')
        submit=self.page.locator('main form [type=submit]')
        submit.click();self.assertFalse(self.page.is_visible('#result'))
        self.page.fill('[name=name]','Thandi');self.page.fill('[name=message]','Weekly clean\nTwo rooms');submit.click()
        self.check_links(['Name: Thandi','Enquiry: Weekly clean\nTwo rooms'])
    def test_no_javascript(self):
        context=self.browser.new_context(java_script_enabled=False);page=context.new_page()
        for path in('contact/','quote/'):
            page.goto(BASE+path)
            self.assertTrue(page.locator('main form [type=submit]').is_disabled())
            self.assertTrue(page.locator('noscript p').first.bounding_box())
        context.close()
    def test_only_this_site_is_contacted(self):
        outside=[];self.page.on('request',lambda r:r.url.startswith(HOST) or outside.append(r.url))
        for path in PAGES:self.page.goto(BASE+path,wait_until='networkidle')
        self.assertEqual(outside,[]);self.assertEqual(self.context.cookies(),[])
    def test_server_rules(self):
        r=get(BASE+'no/such/page');self.assertEqual(r.status,404);self.assertIn(b'We can',r.read())
        r=get(BASE+'services/')
        self.assertEqual(r.headers['X-Content-Type-Options'],'nosniff');self.assertIn("form-action 'self'",r.headers['Content-Security-Policy'])
        for path in PAGES[1:]:self.assertEqual(get(BASE+path.rstrip('/')).url,BASE+path)
        self.assertEqual(get(BASE+'services?x=1').url,BASE+'services/?x=1')
        self.assertEqual(get(BASE+'robots.txt').status,200 if MOUNT=='/' else 404)
    @unittest.skipUnless(os.getenv('AXE_PATH'),'set AXE_PATH to run axe')
    def test_accessibility(self):
        # bypass_csp is for the test tool only. The other tests run with the real policy.
        context=self.browser.new_context(bypass_csp=True);page=context.new_page()
        axe=Path(os.environ['AXE_PATH']).read_text()
        for width in(390,1440):
            page.set_viewport_size({'width':width,'height':900})
            for path in PAGES+['missing']:
                with self.subTest(width=width,path=path):
                    page.goto(BASE+path,wait_until='networkidle');page.evaluate(axe)
                    self.assertEqual(page.evaluate('axe.run().then(r=>r.violations.map(v=>v.id+": "+v.nodes.map(n=>n.target)))'),[])
        context.close()
if __name__=='__main__':unittest.main(verbosity=2)
