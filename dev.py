"""Package only the five public pages and their assets for the dev vhost."""
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import os,subprocess,sys
url='https://www.dev.faraios.com/b/pure-quality-cleaning-services/'
enquiry='https://www.dev.faraios.com/b/pure-quality-cleaning-services/contact#enquire'
os.environ.update(SITE_URL=url,WHATSAPP='')
subprocess.run([sys.executable,'build.py'],check=True)
out=Path('dist')
for path in out.rglob('index.html'):
    s=path.read_text().replace('<head>','<head><meta name="robots" content="noindex,nofollow">')
    if path.parent.name=='contact':
        s=s.replace('Choose a clean and describe your space. You can review your request before sharing it.','Send your enquiry through FaraiOS or call Pure Quality. You can also prepare a summary below to paste into your enquiry.').replace('</p><a class="under" href="tel:0603375800">Call 060 337 5800</a></div></section>',f'</p><div class="actions"><a class="btn" href="{enquiry}">Send an enquiry →</a><a class="outline" href="tel:0603375800">060 337 5800</a></div></div></section>',1).replace('Direct enquiries are not connected yet. Copy this request to share with Pure Quality.', 'Copy your request, then paste it into the FaraiOS enquiry form.').replace('<a id="send"',f'<a class="btn" href="{enquiry}">Open enquiry form →</a><a id="send"')
    # Leave /contact to the server-rendered form, including its authentic POST.
    s=s.replace('contact/', 'quote/')
    s=s.replace('quote/" aria-current="page">Contact', 'quote/">Contact')
    for prefix in ('','../'):
        s=s.replace(f'href="{prefix}quote/">Contact</a>', f'href="{enquiry}">Contact</a>')
    assert 'noindex,nofollow' in s and enquiry in s and '/b/pure-quality/' not in s
    path.write_text(s)
(out/'contact').rename(out/'quote')
sitemap=out/'sitemap.xml'
sitemap.write_text(sitemap.read_text().replace('contact/', 'quote/'))
subprocess.run([sys.executable,'check.py'],check=True)
with ZipFile('../pure-quality-merged.zip','w',ZIP_DEFLATED) as z:
    for path in sorted(out.rglob('*')):
        if path.is_file() and path.suffix in ('.html','.css','.js','.svg','.webp'):
            z.write(path,'pure-quality-cleaning-services/'+path.relative_to(out).as_posix())
    z.write('redirects.conf','pure-quality/.htaccess')
(out/'quote').rename(out/'contact')
subprocess.run([sys.executable,'build.py'],check=True,env={k:v for k,v in os.environ.items() if k!='SITE_URL'})
