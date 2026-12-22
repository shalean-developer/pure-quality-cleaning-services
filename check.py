"""Static checks on dist, for whatever address it was built with."""
import json,re,xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urlsplit
dist=Path('dist')
pages=sorted(dist.rglob('index.html'))
sitemap={e.text for e in ET.parse(dist/'sitemap.xml').findall('.//{*}loc')}
base=min(sitemap,key=len).rstrip('/')
mount=urlsplit(base).path+'/'
indexable='noindex' not in (dist/'index.html').read_text()
urls,titles,descriptions=set(),set(),set()
for page in pages+[dist/'404.html']:
    html=page.read_text()
    assert html.count('<h1>')==1,page
    levels=[int(n) for n in re.findall('<h([1-6])[ >]',html)]
    assert all(b-a<=1 for a,b in zip(levels,levels[1:])),f'{page} skips a heading level'
    ids=re.findall(' id="(.*?)"',html)
    assert len(ids)==len(set(ids)),f'{page} repeats an id'
    assert all('alt=' in tag for tag in re.findall('<img .*?>',html)),page
    assert 'faraios' not in html.replace(base,'').lower(),f'{page} still depends on FaraiOS'
    assert ('noindex' in html)==(page.name=='404.html' or not indexable),page
    refs=re.findall('(?:href|src)="(.*?)"',html)+[p.split()[0] for s in re.findall('srcset="(.*?)"',html) for p in s.split(',')]
    for ref in refs:
        u=urlsplit(ref)
        if u.scheme:continue
        target=dist/u.path[len(mount):] if u.path.startswith(mount) else page.parent/u.path if u.path else page
        if target.is_dir():target=target/'index.html'
        assert target.is_file(),f'{page}: {ref}'
        if u.fragment:assert f'id="{u.fragment}"' in target.read_text(),f'{page}: {ref}'
    if page.name=='404.html':continue
    data=json.loads(re.search('application/ld\\+json">(.*?)</script>',html)[1])
    assert f'rel="canonical" href="{data["url"]}"' in html
    urls.add(data['url'])
    assert len(data['name'])<=65 and 70<=len(data['description'])<=160,page
    titles.add(data['name'])
    descriptions.add(data['description'])
assert len(pages)==len(titles)==len(descriptions)==len(urls)==7 and urls==sitemap
print('Seven pages and the 404 page passed link, anchor, heading, metadata and structured data checks for '+base)
