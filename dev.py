"""Build the complete development deployment and contact-only update."""
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED,ZipInfo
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
            name='contact/index.html'
            s=s.replace('../',base).replace(base+'contact#enquire','mailto:pamellachaitezvi@gmail.com').replace('Open enquiry form →','Email your enquiry →').replace('</head>','<script defer src="/b/pure-quality-cleaning-services/assets/contact.js"></script></head>')
            assert 'contact.js' in s and 'mailto:' in s and 'contact.css' in s
        files[name]=s.encode()
    files['assets/contact.js']=Path('contact.js').read_bytes()
    files['.htaccess']=Path('contact.conf').read_bytes()
    for package,patch in [('pure-quality-merged.zip',False),('pq-contact-route.zip',True)]:
        with ZipFile('../'+package,'w',ZIP_DEFLATED) as z:
            for name,data in files.items():
                if not patch or name in ('.htaccess','contact/index.html','assets/contact.css','assets/contact.js'):
                    info=ZipInfo(slug+'/'+name)
                    info.external_attr=0o100644 << 16
                    z.writestr(info,data,compress_type=ZIP_DEFLATED)
            if not patch:z.write('redirects.conf','pure-quality/.htaccess')
finally:
    build(os.environ)
