"""Static checks on dist. Run after build.py, with the same environment."""
import json,os,re,xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urlsplit
dist=Path('dist')
pages=sorted(dist.rglob('index.html'))
base=os.getenv('SITE_URL','https://www.faraios.com/b/pure-quality-cleaning-services').rstrip('/')
mount=urlsplit(base).path+'/'
dev='dev.' in urlsplit(base).netloc
urls,titles,descriptions=set(),set(),set()
for page in pages+[dist/'404.html']:
    html=page.read_text()
    assert html.count('<h1>')==1,page
    levels=[int(n) for n in re.findall('<h([1-6])[ >]',html)]
    assert all(b-a<=1 for a,b in zip(levels,levels[1:])),f'{page} skips a heading level'
    ids=re.findall(' id="(.*?)"',html)
    assert len(ids)==len(set(ids)),f'{page} repeats an id'
    assert all('alt=' in tag for tag in re.findall('<img .*?>',html)),page
    if not dev:assert 'dev.faraios.com' not in html,f'{page} links to the development site'
    assert ('noindex' in html)==(os.getenv('NOINDEX')=='1' or page.name=='404.html'),page
    refs=re.findall('(?:href|src)="(.*?)"',html)+[p.split()[0] for s in re.findall('srcset="(.*?)"',html) for p in s.split(',')]
    for ref in refs:
        u=urlsplit(ref)
        if u.scheme or ref.startswith('/account/'):continue
        target=dist/u.path[len(mount):] if u.path.startswith(mount) else page.parent/u.path if u.path else page
        if target.is_dir():target=target/'index.html'
        assert target.is_file(),f'{page}: {ref}'
        if u.fragment:assert f'id="{u.fragment}"' in target.read_text(),f'{page}: {ref}'
    if page.name=='404.html':continue
    data=json.loads(re.search('application/ld\\+json">(.*?)</script>',html)[1])
    assert f'rel="canonical" href="{data["url"]}"' in html
    assert len(data['name'])<=65 and 70<=len(data['description'])<=160,page
    urls.add(data['url'])
    titles.add(data['name'])
    descriptions.add(data['description'])
assert len(pages)==len(titles)==len(descriptions)==len(urls)==6
assert all(u.startswith(base+'/') for u in urls)
assert urls=={e.text for e in ET.parse('dist/sitemap.xml').findall('.//{*}loc')}
print(f'{"Development" if dev else "Production"} build: six pages and the 404 page passed link, anchor, heading, metadata, structured data and sitemap checks.')
