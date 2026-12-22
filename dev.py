"""Build the deployment packages in the repository root.

pure-quality-merged.zip      full site for www.dev.faraios.com (noindex)
pq-contact-route.zip         contact page and shared styles, for www.dev.faraios.com
pure-quality-production.zip  full site for www.faraios.com (indexable)
"""
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED,ZipInfo
import os,subprocess,sys
slug='pure-quality-cleaning-services'
out=Path('dist')
kinds=('.html','.css','.js','.svg','.webp','.jpg')
# The contact page, plus the shared files it and .htaccess rely on.
contact_only=('.htaccess','404.html','contact-page.html','assets/contact.css','assets/contact.js','assets/site.css','assets/site.js')
def build(host,**extra):
    env=dict(os.environ,SITE_URL=f'https://{host}/b/{slug}',NOINDEX='',CUSTOMER_HELP='')
    env.update(extra)
    subprocess.run([sys.executable,'build.py'],check=True,env=env)
    subprocess.run([sys.executable,'check.py'],check=True,env=env)
def collect(suffixes):
    files={p.relative_to(out).as_posix():p.read_bytes() for p in sorted(out.rglob('*')) if p.is_file() and p.suffix in suffixes}
    files['contact-page.html']=files.pop('contact/index.html')  # See contact.conf.
    files['.htaccess']=Path('contact.conf').read_bytes()
    return files
def package(name,files,redirects=True):
    entries={f'{slug}/{path}':data for path,data in files.items()}
    if redirects:entries['pure-quality/.htaccess']=Path('redirects.conf').read_bytes()
    with ZipFile(name,'w',ZIP_DEFLATED) as z:
        for path,data in entries.items():
            info=ZipInfo(path)  # Fixed timestamp, so the same source gives the same file.
            info.external_attr=0o100644 << 16
            z.writestr(info,data,compress_type=ZIP_DEFLATED)
try:
    build('www.dev.faraios.com',NOINDEX='1',CUSTOMER_HELP='1',WHATSAPP='')
    dev=collect(kinds)
    package('pure-quality-merged.zip',dev)
    package('pq-contact-route.zip',{k:v for k,v in dev.items() if k in contact_only},redirects=False)
finally:
    build('www.faraios.com')  # Always leave dist as the production build.
package('pure-quality-production.zip',collect(kinds+('.xml',)))
