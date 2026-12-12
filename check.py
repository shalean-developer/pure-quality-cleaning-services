import json,re,xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urlsplit
pages=list(Path('dist').rglob('index.html'))
urls=set()
titles=set()
descriptions=set()
for page in pages:
    html=page.read_text()
    assert html.count('<h1>')==1
    data=json.loads(re.search('application/ld\\+json">(.*?)</script>',html)[1])
    assert f'rel="canonical" href="{data["url"]}"' in html
    urls.add(data['url'])
    titles.add(data['name'])
    descriptions.add(data['description'])
    for ref in re.findall('(?:href|src)="(.*?)"',html):
        u=urlsplit(ref)
        if u.scheme:continue
        target=page.parent/u.path
        if target.is_dir():target=target/'index.html'
        assert target.is_file(),target
        if u.fragment:assert f'id="{u.fragment}"' in target.read_text()
assert len(pages)==len(titles)==len(descriptions)==len(urls)==5
assert urls=={e.text for e in ET.parse('dist/sitemap.xml').findall('.//{*}loc')}
print('Five pages passed link, anchor, metadata, structured data and sitemap checks.')
