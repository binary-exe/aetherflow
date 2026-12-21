"""Verify the published HTML, assets, navigation, XML and structured data offline."""
import collections
import json
import re
import xml.etree.ElementTree as XML
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit
from build import BASE, OUT, pages, url, asset

class Parsed(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.attrs=collections.defaultdict(list)
        self.ids=set()
        self.form_fields=[]
        self.meta={}
        self.links=[]
        self.content=collections.defaultdict(str)
        self.stack=[]
        self.feed(text)
        self.close()
        assert not self.stack, self.stack
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        assert len(a)==len(attrs), (tag,attrs)
        self.attrs[tag].append(a)
        if 'form' in self.stack and tag in ('input','textarea','select'):
            self.form_fields.append(a)
        if 'id' in a:
            assert a['id'] not in self.ids, a
            self.ids.add(a['id'])
        if tag=='meta':
            k=a.get('name') or a.get('property')
            if k:
                assert k not in self.meta, k
                self.meta[k]=a['content']
        if tag in ('a','link','img','script','form'):
            ref=a.get('href') or a.get('src') or a.get('action')
            if ref:
                assert ref!='#', a
                self.links.append(ref)
            else:
                assert tag=='script' and a.get('type')=='application/ld+json', (tag,a)
        if tag not in 'area base br col embed hr img input link meta param source track wbr'.split():
            self.stack.append(tag)
    def handle_endtag(self,tag):
        assert self.stack.pop()==tag, (self.stack,tag)
    def handle_data(self,data):
        for t in self.stack:
            if t in ('title','h1','script','main'):
                self.content[t]+=data

def check():
    assert __debug__, 'Run without Python -O'
    urls=XML.parse(OUT/'sitemap.xml').findall('.//{http://www.sitemaps.org/schemas/sitemap/0.9}loc')
    listed=[item.text for item in urls]
    expected={BASE+url(k) for k,p in pages.items() if not p.get('private')}
    assert set(listed)==expected and len(listed)==len(expected)
    robots=(OUT/'robots.txt').read_text().splitlines()
    assert robots==['User-agent: *','Allow: /','',f'Sitemap: {BASE}/sitemap.xml']
    docs={}
    for html in OUT.rglob('*.html'):
        key='/'+html.relative_to(OUT).as_posix().removesuffix('index.html')
        docs[key]=Parsed(html.read_text('utf-8'))
    assert set(docs)=={url(k) if k!='404' else '/404.html' for k in pages}
    for key in ('title','h1'):
        assert len({d.content[key] for d in docs.values()})==len(docs),key
    assert len({d.meta['description'] for d in docs.values()})==len(docs)
    assert {'services','why-us','contact','portfolio'}<=docs['/'].ids
    routes=collections.defaultdict(set)
    links=forms=services=articles=0
    for route,doc in docs.items():
        page=BASE+route
        assert all(len(doc.attrs[t])==1 for t in ('title','h1','main','html'))
        assert doc.attrs['html'][0]['lang']=='en' and doc.meta['viewport']
        assert all('alt' in i for i in doc.attrs['img'])
        assert 'noindex' in doc.meta['robots'] if page not in expected else 'noindex' not in doc.meta['robots']
        if page in expected:
            assert [a['href'] for a in doc.attrs['link'] if a['rel']=='canonical']==[page]
            assert doc.meta['og:url']==page and doc.meta['og:title']==doc.content['title']
            assert doc.meta['og:description']==doc.meta['description']
            assert doc.meta['twitter:image']==doc.meta['og:image']==BASE+'/assets/share.png'
            obj=json.loads(doc.content['script'])
            assert obj['@context']=='https://schema.org'
            types={node['@type']:node for node in obj['@graph']}
            assert types['Organization']['url']==BASE+'/' and types['WebSite']['url']==BASE+'/'
            assert (types.get('WebPage') or types.get('AboutPage'))['url']==page
            if route!='/':
                items=types['BreadcrumbList']['itemListElement']
                assert [i['item'] for i in items]==[BASE+'/',page]
            kind=pages[route.strip('/')]['kind']
            if kind in ('Service','Article'):
                assert types[kind]['name']==doc.content['h1']
                assert types[kind]['url']==page
                services+=kind=='Service'
                articles+=kind=='Article'
        if page in expected and route!='/privacy/':
            form,=doc.attrs['form']
            assert form['method'].upper()=='POST' and form['action']=='/thanks/'
            assert form['name']=='contact' and form['data-netlify']=='true'
            inputs=doc.form_fields
            assert {'name','email','requirements'}=={i['name'] for i in inputs if 'required' in i}
            assert {'bot-field','page','sourceHost','entryPage','referral'}<={i['name'] for i in inputs}
            assert any(i.get('name')=='form-name' and i['value']=='contact' for i in inputs)
            forms+=1
        for ref in doc.links:
            target=urlsplit(urljoin(page,ref))
            if target.scheme=='mailto' or target.hostname!='aetherflow.tech':
                assert target.scheme in ('https','mailto')
                continue
            links+=1
            path=target.path
            if path.endswith(('.css','.js')):
                assert ref==asset(path[1:]),(route,ref)
            if path in docs:
                routes[route].add(path)
                assert not target.fragment or target.fragment in docs[path].ids,(route,ref)
            else:
                assert (OUT/path[1:]).is_file(),(route,ref)
    seen={'/'}
    while True:
        expanded=seen.union(*(routes[key] for key in seen))
        if expanded==seen: break
        seen=expanded
    assert not expected-{BASE+k for k in seen}
    assets=OUT/'assets'
    for src in re.findall(r'url\(([^)]+)\)',(assets/'site.css').read_text('utf-8')):
        assert (assets/src).is_file(),src
    assert (OUT/'favicon.ico').read_bytes()[:6]==bytes([0,0,1,0,1,0])
    assert (assets/'inter-latin.woff2').read_bytes()[:4]==b'wOF2'
    for svg in assets.glob('*.svg'): XML.parse(svg)
    for name,size in [('share.png',(1200,630)),('apple-touch-icon.png',(180,180))]:
        raw=(assets/name).read_bytes()
        assert (int.from_bytes(raw[16:20],'big'),int.from_bytes(raw[20:24],'big'))==size
    print(f'PASS: {len(docs)} HTML files, {len(listed)} indexable URLs, {links} local references, {forms} forms, {services} services, {articles} articles.')

if __name__=='__main__':
    check()
