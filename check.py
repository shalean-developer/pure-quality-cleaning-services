"""Static checks on dist. Works with or without a domain set in build.py."""
import json,re,xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urlsplit
dist=Path('dist')
pages=sorted(dist.rglob('index.html'))
sitemap=dist/'sitemap.xml'
urls,titles,descriptions=set(),set(),set()
for page in pages+[dist/'404.html']:
    html=page.read_text()
    assert html.count('<h1>')==1,page
    levels=[int(n) for n in re.findall('<h([1-6])[ >]',html)]
    assert all(b-a<=1 for a,b in zip(levels,levels[1:])),f'{page} skips a heading level'
    ids=re.findall(' id="(.*?)"',html)
    assert len(ids)==len(set(ids)),f'{page} repeats an id'
    assert all('alt=' in tag for tag in re.findall('<img .*?>',html)),page
    assert 'faraios' not in html.lower(),f'{page} still depends on FaraiOS'
    assert ('noindex' in html)==(page.name=='404.html'),page
    refs=re.findall('(?:href|src)="(.*?)"',html)+[p.split()[0] for s in re.findall('srcset="(.*?)"',html) for p in s.split(',')]
    for ref in refs:
        u=urlsplit(ref)
        if u.scheme:continue
        target=dist/u.path[1:] if u.path.startswith('/') else page.parent/u.path if u.path else page
        if target.is_dir():target=target/'index.html'
        assert target.is_file(),f'{page}: {ref}'
        if u.fragment:assert f'id="{u.fragment}"' in target.read_text(),f'{page}: {ref}'
    if page.name=='404.html':continue
    data=json.loads(re.search('application/ld\\+json">(.*?)</script>',html)[1])
    assert ('rel="canonical"' in html)==sitemap.exists(),page
    if sitemap.exists():
        assert f'rel="canonical" href="{data["url"]}"' in html
        urls.add(data['url'])
    assert len(data['name'])<=65 and 70<=len(data['description'])<=160,page
    titles.add(data['name'])
    descriptions.add(data['description'])
assert len(pages)==len(titles)==len(descriptions)==7
if sitemap.exists():
    assert len(urls)==7 and urls=={e.text for e in ET.parse(sitemap).findall('.//{*}loc')}
print('Seven pages and the 404 page passed link, anchor, heading, metadata and structured data checks.')
if not sitemap.exists():print('No domain is set yet, so there are no canonical links or sitemap. See README.md.')
