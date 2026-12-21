"""Build the Netlify publish directory with Python 3.10+ and no packages."""
import json
import hashlib
from pathlib import Path
from html import escape as esc
from pages import pages

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'public'
BASE = 'https://aetherflow.tech'
SOCIAL = 'https://www.linkedin.com/company/aetherflow-technologies/'
MAIL = 'contact@aetherflow.tech'
BRAND = 'AetherFlow'
ORG = BASE + '/#organization'
SITE = BASE + '/#website'
MARK = '<img src="/assets/mark.svg" width="36" height="36" alt="">'
BRAND_LINK = f'<a class="brand" href="/">{MARK}{BRAND}</a>'
ARROW = '<span aria-hidden="true">↗</span>'
service_keys = [slug for slug, p in pages.items() if p['kind'] == 'Service']
resources = [slug for slug, p in pages.items() if p['kind'] == 'Article']

def url(slug):
    return '/' + slug + '/' if slug else '/'

def link(slug, text=None, css=''):
    return f'<a href="{url(slug)}" class="{css}">{esc(text or pages[slug]["label"])}</a>'

def sidebar(keys):
    return ''.join(link(k) for k in keys)

def graph(slug, p):
    absolute = BASE + url(slug)
    page_id = absolute + '#page'
    node = {'@type':p.get('page_type','WebPage'), '@id':page_id, 'url':absolute,
            'name':p['title'], 'description':p['description'], 'inLanguage':'en',
            'isPartOf':{'@id':SITE}, 'publisher':{'@id':ORG}}
    nodes = [
        {'@type':'Organization', '@id':ORG, 'name':BRAND, 'url':BASE+'/',
         'logo':BASE+'/assets/apple-touch-icon.png', 'sameAs':[SOCIAL], 'email':MAIL},
        {'@type':'WebSite','@id':SITE,'name':BRAND,'url':BASE+'/', 'publisher':{'@id':ORG}}, node]
    if slug:
        node['breadcrumb'] = {'@id':absolute+'#breadcrumb'}
        nodes.append({'@type':'BreadcrumbList','@id':absolute+'#breadcrumb',
                      'itemListElement':[{'@type':'ListItem','position':1,'name':'Home','item':BASE+'/'},
                                         {'@type':'ListItem','position':2,'name':p['label'],'item':absolute}]})
    if p['kind'] in ('Service','Article'):
        entity = {'@type':p['kind'], '@id':absolute+'#main', 'name':p['heading'],
                  'description':p['description'],'url':absolute,'mainEntityOfPage':{'@id':page_id}}
        if p['kind']=='Service':
            entity.update(provider={'@id':ORG},serviceType=p['label'])
        else:
            entity.update(headline=p['heading'],author={'@id':ORG}, publisher={'@id':ORG},
                          image=BASE+'/assets/share.png', inLanguage='en')
        node['mainEntity']={'@id':entity['@id']}
        nodes.append(entity)
    if not slug or p.get('page_type')=='AboutPage':
        node['about']={'@id':ORG}
    return json.dumps({'@context':'https://schema.org','@graph':nodes}, ensure_ascii=False, separators=(',',':')).replace('<','\\u003c')

def asset(path):
    """Keep a cached stylesheet or script from breaking a later HTML release."""
    digest=hashlib.sha256((OUT/path).read_bytes()).hexdigest()[:12]
    return f'/{path}?v={digest}'

def head(slug, p):
    title = esc(p['title']) + ' | AetherFlow'
    desc = esc(p['description'])
    kind = 'article' if p['kind']=='Article' else 'website'
    canonical = BASE + url(slug)
    robots = 'noindex,follow' if p.get('private') else 'max-image-preview:large'
    metadata = '' if p.get('private') else f"""
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="{kind}">
<meta property="og:site_name" content="AetherFlow">
<meta property="og:url" content="{canonical}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{BASE}/assets/share.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="AetherFlow — AI automation, agents and CRM integrations">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{BASE}/assets/share.png">
<script type="application/ld+json">{graph(slug,p)}</script>"""
    calc = f'<script defer src="{asset("assets/calculate.js")}"></script>' if slug=='automation-roi-calculator' else ''
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="/assets/mark.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preload" href="/assets/inter-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{asset('assets/site.css')}">
<script defer src="{asset('assets/site.js')}"></script>{calc}{metadata}
</head>"""

def common(slug, p):
    has_form = not p.get('private') and slug != 'privacy'
    target = '#contact' if has_form else '/#contact'
    heading = f"""<a class="skip" href="#main">Skip to content</a>
<header><div class="wrap top">{BRAND_LINK}
<nav id="nav" aria-label="Main"><a href="/#services">Services</a><a href="/#portfolio">Our work</a><a href="/#guides">Resources</a><a href="/about/">About</a></nav>
<a class="btn dark nav-cta" href="{target}"><span class="cta-wide">Discuss a project</span><span class="cta-mini">Contact</span>{ARROW}</a>
<button type="button" class="menu" id="menu-button" aria-controls="nav" aria-expanded="false" aria-label="Menu" hidden><span></span><span></span></button>
</div></header>"""
    footer = f"""<footer><div class="wrap">
<div class="foot-grid"><div>{BRAND_LINK}<p>AI automation engineering for agencies and B2B teams.</p><a href="mailto:{MAIL}">{MAIL}</a></div>
<div><strong>Services</strong>{sidebar(service_keys)}</div>
<div><strong>Resources</strong>{sidebar(resources)}{link('automation-roi-calculator')}</div>
<div><strong>Company</strong>{link('about')}<a href="/#portfolio">Our work</a><a href="{SOCIAL}">LinkedIn {ARROW}</a><a href="{target}">Contact</a></div></div>
<div class="foot-end"><span>© 2026 AetherFlow</span>{link('privacy')}</div></div></footer>"""
    return heading, footer, has_form

def form(slug):
    options = ''.join(f'<option>{esc(pages[k]["label"])}</option>' for k in service_keys)
    return f"""<section id="contact" class="contact"><div class="wrap contact-grid">
<div><div class="kicker">Project enquiries</div>
<h2>What would you like to automate?</h2>
<p>Tell us what starts the process, which tools it touches and where it breaks. We’ll reply with the questions we need to scope the work.</p>
<p>Prefer email?<br><a href="mailto:{MAIL}">{MAIL} {ARROW}</a></p></div>
<form method="POST" name="contact" data-netlify="true" netlify-honeypot="bot-field" action="/thanks/">
<input type="hidden" name="form-name" value="contact">
<input type="hidden" name="page" value="{url(slug)}">
<input type="hidden" name="entryPage" value="{url(slug)}">
<input type="hidden" name="subject" data-remove-prefix value="New Project Enquiry | AetherFlow">
<input type="hidden" name="sourceHost" value="Unknown">
<input type="hidden" name="detectedSource" value="Unknown">
<p hidden><label>Leave this empty <input name="bot-field" autocomplete="off" tabindex="-1"></label></p>
<div class="pair">
<label>Name<input name="name" autocomplete="name" maxlength="100" required></label>
<label>Work email<input type="email" name="email" autocomplete="email" maxlength="254" required></label></div>
<div class="pair"><label>Company <span>(optional)</span><input name="company" autocomplete="organization" maxlength="150"></label>
<label>Service <span>(optional)</span><select name="service"><option value="">Help me choose</option>{options}</select></label></div>
<label>Project brief<textarea name="requirements" rows="4" maxlength="3000" required placeholder="We use HubSpot and need to route enquiries from…"></textarea></label>
<label>How did you find us? <span>(optional)</span><select name="referral"><option value="">Choose a source</option>
<option>Google Search</option><option>Other search engine</option><option>Perplexity</option><option>Claude</option><option>Gemini</option><option>ChatGPT</option><option>Google AI</option><option>Other AI assistant</option><option>LinkedIn</option><option>Recommendation</option><option>Other</option></select></label>
<p class="fine">Please leave out passwords and client data. Read our <a href="/privacy/">privacy notice</a>.</p>
<button type="submit" class="btn">Send project brief {ARROW}</button></form></div></section>"""

def inner(slug,p):
    intro = f"""<div class="interior"><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><span aria-current="page">{esc(p['label'])}</span></nav>
<div class="kicker">{esc(p['group'])}</div><h1>{esc(p['heading'])}</h1>
<p class="lead">{esc(p['intro'])}</p>"""
    if p['kind']=='Service':
        intro+=f'<a class="btn" href="#contact">Discuss this project {ARROW}</a>'
    if p['kind']=='Article':
        intro+='<p class="byline">By <a href="/about/">AetherFlow</a></p>'
    intro+='</div></div>'
    if p.get('private'):
        return intro+'<div class="wrap simple">'+p['body']+'</div>'
    side_target='/#contact' if slug=='privacy' else '#contact'
    side = '<aside><div class="sticky"><strong>Explore next</strong>'+sidebar(p.get('related',[]))+'<a class="special" href="'+side_target+'">Start a conversation '+ARROW+'</a></div></aside>'
    return intro+'<div class="wrap reading"><article>'+p['body']+'</article>'+side+'</div>'

def generate():
    paths=[]
    for slug,p in pages.items():
        header,footer,with_form=common(slug,p)
        content=inner(slug,p) if slug else (ROOT/'home.html').read_text('utf-8')
        html = f"""{head(slug,p)}
<body>
{header}
<main id="main">
{content}
{form(slug) if with_form else ''}
</main>
{footer}
</body>
</html>
"""
        path = OUT/'404.html' if slug=='404' else OUT/slug/'index.html'
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_text(html, encoding='utf-8', newline='\n')
        if not p.get('private'):
            paths.append(f'  <url><loc>{BASE}{url(slug)}</loc></url>')
    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">', *paths, '</urlset>', '']
    (OUT/'sitemap.xml').write_text('\n'.join(sitemap),encoding='utf-8',newline='\n')
    print(f'Built {len(pages)} pages. Sitemap has {len(paths)} URLs.')

if __name__=='__main__':
    generate()
