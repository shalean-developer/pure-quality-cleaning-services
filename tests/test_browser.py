"""Serve a release package from Apache with its own .htaccess and drive it in Chromium.

Needs apache2 (rewrite, headers and cgi modules), playwright and, optionally, AXE_PATH
pointing at axe.min.js for the accessibility checks. Run: python3 tests/test_browser.py
"""
import ast,os,shutil,subprocess,sys,tempfile,time,unittest,urllib.request,urllib.error
from pathlib import Path
from zipfile import ZipFile
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parent.parent
MODS='/usr/lib/apache2/modules'
PORT=8137
PACKAGE=os.getenv('PACKAGE','pure-quality-production.zip')
HOST=f'http://localhost:{PORT}'
BASE=HOST+'/b/pure-quality-cleaning-services/'
PAGES=['','services/','how-it-works/','areas/','contact/','quote/']
WIDTHS=[320,390,768,1024,1440]
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*a):return None
def get(url,**headers):
    try:return urllib.request.build_opener(NoRedirect).open(urllib.request.Request(url,headers=headers))
    except urllib.error.HTTPError as e:return e
class Site(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp=Path(tempfile.mkdtemp());cls.tmp.chmod(0o755)
        web=cls.tmp/'web';cgi=cls.tmp/'cgi';cgi.mkdir();cgi.chmod(0o777);web.mkdir()
        ZipFile(ROOT/PACKAGE).extractall(web/'b')
        shutil.copy(ROOT/'tests/stub_form.py',cgi/'index.cgi');(cgi/'index.cgi').chmod(0o755)
        cls.cgi=cgi
        conf=cls.tmp/'httpd.conf'
        mods=['mpm_prefork','authz_core','dir','mime','alias','rewrite','headers','cgi']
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
ScriptAlias /index.php {cgi}/index.cgi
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
        for f in('mode','posts'):(self.cgi/f).unlink(missing_ok=True)
        self.problems=[]
        self.context=self.browser.new_context(viewport={'width':1440,'height':900})
        self.page=self.context.new_page()
        self.watch(self.page)
    def tearDown(self):self.context.close()
    def watch(self,page):
        page.on('console',lambda m:m.type=='error' and self.problems.append(m.text))
        page.on('pageerror',lambda e:self.problems.append(str(e)))
        page.on('requestfailed',lambda r:self.problems.append('failed '+r.url))
    def posts(self):
        f=self.cgi/'posts'
        return [ast.literal_eval(l) for l in f.read_text().splitlines()] if f.exists() else []
    def open_form(self):
        self.page.goto(BASE+'contact/');self.page.wait_for_selector('#contact-form form')

    def test_pages_load_at_every_width_without_errors_or_overflow(self):
        for width in WIDTHS:
            self.page.set_viewport_size({'width':width,'height':900})
            for path in PAGES+['contact']:
                with self.subTest(width=width,path=path):
                    self.assertEqual(self.page.goto(BASE+path,wait_until='networkidle').status,200)
                    self.assertLessEqual(self.page.evaluate('document.documentElement.scrollWidth-innerWidth'),0)
                    self.assertEqual(self.page.evaluate('[...document.images].filter(i=>!i.complete||!i.naturalWidth).length'),0)
                    self.assertTrue(self.page.title() and self.page.locator('meta[name=description]').get_attribute('content'))
        self.assertEqual(self.problems,[])
    def test_every_internal_link_resolves(self):
        links=set()
        for path in PAGES+['contact','missing/page']:
            self.page.goto(BASE+path)
            links|=set(self.page.eval_on_selector_all('a[href]','a=>a.map(x=>x.href)'))
        links.discard(BASE+'missing/page#main')  # The 404 page's own skip link.
        for link in sorted(l for l in links if l.startswith(HOST) and '/account/' not in l):  # FaraiOS serves /account/.
            with self.subTest(link=link):self.assertEqual(get(link.split('#')[0]).status,200)
        self.assertFalse([l for l in links if 'dev.faraios.com' in l])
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
    def test_quote_validation_and_handoff_to_enquiry(self):
        self.page.goto(BASE+'quote/?service=1')
        submit=self.page.locator('main form button')
        submit.click();self.assertFalse(self.page.is_visible('#result'))
        self.page.fill('[name=area]','   ');self.page.fill('[name=size]','2 bedrooms')
        submit.click();self.assertFalse(self.page.is_visible('#result'))
        self.page.fill('[name=area]','Woodstock <b>x</b>')
        self.page.fill('[name=day]','2020-01-01')
        submit.click();self.assertFalse(self.page.is_visible('#result'),'past date accepted')
        self.page.fill('[name=day]','');submit.click()
        text=self.page.inner_text('#result pre')
        self.assertIn('Service: Deep cleaning',text);self.assertIn('Area: Woodstock <b>x</b>',text);self.assertNotIn('Preferred date',text)
        self.page.click('#continue');self.page.wait_for_selector('#contact-form form')
        self.assertEqual(self.page.url,BASE+'contact/#enquire')
        self.assertEqual(self.page.input_value('#contact-form textarea'),text)
        self.assertEqual(self.posts(),[],'nothing may be sent before the customer presses Send')
    def test_enquiry_form_posts_once_with_token(self):
        self.open_form()
        self.page.click('#contact-form button');self.assertEqual(self.posts(),[],'empty form sent')
        self.page.fill('[name=name]','Test Person');self.page.fill('[name=email]','not-an-email');self.page.fill('[name=message]','Test only')
        self.page.click('#contact-form button');self.assertEqual(self.posts(),[],'bad email sent')
        self.page.fill('[name=email]','test@example.com')
        self.page.dblclick('#contact-form button');self.page.wait_for_selector('text=STUB RECEIVED')
        self.assertEqual(len(self.posts()),1);self.assertEqual(self.posts()[0]['token'],['test-token'])
    def test_enquiry_falls_back_to_email(self):
        for mode in('500','evil'):
            (self.cgi/'mode').write_text(mode)
            self.page.goto(BASE+'contact/',wait_until='networkidle')
            self.assertEqual(self.page.locator('#contact-form form').count(),0,mode)
            self.assertTrue(self.page.get_attribute('#contact-form a','href').startswith('mailto:'))
    def test_no_javascript(self):
        context=self.browser.new_context(java_script_enabled=False);page=context.new_page()
        page.goto(BASE+'contact/');self.assertTrue(page.is_visible('#contact-form a[href^="mailto:"]'));context.close()
    def test_server_rules(self):
        old=HOST+'/b/pure-quality/'
        for path,target in [('',''),('services','services/'),('contact','contact/'),('contact/','contact/'),('quote/','quote/'),('areas/index.html?x=1','areas/?x=1')]:
            r=get(old+path);self.assertEqual((r.status,r.headers['Location'].replace(HOST,'')),(301,'/b/pure-quality-cleaning-services/'+target))
        r=get(BASE+'no/such/page');self.assertEqual(r.status,404);self.assertIn(b'We can',r.read())
        r=get(BASE+'services/')
        self.assertEqual(r.headers['X-Content-Type-Options'],'nosniff');self.assertIn("form-action 'self'",r.headers['Content-Security-Policy'])
        r=get(BASE+'contact');self.assertIn('X-Pure-Quality-Form',r.headers['Vary'])
        self.assertIn(b'<title>Native',get(BASE+'contact',**{'X-Pure-Quality-Form':'native'}).read())
        # A redirected POST loses the enquiry, so it must reach the platform directly.
        for path in('contact','contact/'):
            r=urllib.request.build_opener(NoRedirect).open(urllib.request.Request(BASE+path,data=b'name=x'))
            self.assertIn(b'STUB RECEIVED',r.read())
        for path in('contact/index.html','contact-page.html'):self.assertEqual(get(BASE+path).status,301)
        self.assertEqual(get(BASE+'sitemap.xml').status,200 if 'production' in PACKAGE else 404)  # Dev is not indexed.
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
