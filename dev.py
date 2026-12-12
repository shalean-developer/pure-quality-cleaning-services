"""Build the complete development deployment and contact-only update."""
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import os,subprocess,sys
slug='pure-quality-cleaning-services'
base='https://www.dev.faraios.com/b/'+slug+'/'
out=Path('dist')
def build(env):
    subprocess.run([sys.executable,'build.py'],check=True,env=env)
    subprocess.run([sys.executable,'check.py'],check=True)
try:
    build(dict(os.environ,SITE_URL=base,WHATSAPP=''))
    files={}
    for path in sorted(out.rglob('*')):
        if not path.is_file() or path.suffix not in ('.html','.css','.js','.svg','.webp'): continue
        name=path.relative_to(out).as_posix()
        if path.suffix!='.html':
            files[name]=path.read_bytes()
            continue
        s=path.read_text().replace('<head>','<head><meta name="robots" content="noindex,nofollow">')
        s=s.replace('contact/', 'contact')
        if name=='contact/index.html':
            name='contact-view.html'
            s=s.replace('../',base).replace('contact#enquire','contact?native=1#enquire').replace('</head>','<script defer src="assets/contact.js"></script></head>')
            assert 'native=1' in s and 'mailto:' in s and 'contact.css' in s
        files[name]=s.encode()
    files['assets/contact.js']=Path('contact.js').read_bytes()
    files['.htaccess']=Path('contact.conf').read_bytes()
    for package,patch in [('pure-quality-merged.zip',False),('pq-contact-update.zip',True)]:
        with ZipFile('../'+package,'w',ZIP_DEFLATED) as z:
            for name,data in files.items():
                if not patch or name in ('.htaccess','contact-view.html','assets/contact.css','assets/contact.js'):
                    z.writestr(slug+'/'+name,data)
            if not patch:z.write('redirects.conf','pure-quality/.htaccess')
finally:
    build(os.environ)
