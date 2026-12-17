#!/usr/bin/env python3
"""Build Ludver's static, GitHub Pages-compatible catalogue. Python stdlib only."""
from pathlib import Path
from html import escape
from urllib.parse import quote, urlencode
import json
import re
from resources import build_resources, related_formats

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / 'catalogue-data.json').read_text())
CATEGORIES = DATA['categories']
PRODUCTS = [(c, p) for c in CATEGORIES for p in c['products']]
VERSION = 'ludver-catalogue-62-20261217'
PAGES = []
CONFIG_SOURCE = (ROOT / 'site-config.js').read_text()
ENQUIRY_ADDRESS = re.search(r'enquiryAddress:\s*"([^"]+)"', CONFIG_SOURCE).group(1)
ENQUIRY_SUBJECT = re.search(r'enquirySubject:\s*"([^"]+)"', CONFIG_SOURCE).group(1)
GMAIL_FALLBACK = 'https://mail.google.com/mail/?' + urlencode({'view':'cm','fs':'1','to':ENQUIRY_ADDRESS,'su':ENQUIRY_SUBJECT})

def e(value):
    return escape(str(value), quote=True)

def cat_url(c):
    return '/packaging/' + c['id'] + '/'

def product_url(p):
    return '/formats/' + p['slug'] + '/'

def image_slug(p):
    return p.get('imageSlug', p['slug'])

def photo(c, p=None, eager=False):
    name = image_slug(p) if p else 'category-' + c['id']
    label = p['name'] if p else c['title']
    priority = ' fetchpriority="high"' if eager else ''
    return f'<img src="/assets/catalogue/{e(name)}.webp" alt="Illustrative packaging concept: {e(label.lower())}" width="640" height="640" loading="{"eager" if eager else "lazy"}" decoding="async"{priority}>'

def arrow():
    return '<span aria-hidden="true">↗</span>'

def packaging_menu(path, active):
    container_labels = {
        'glass-containers': 'Glass',
        'plastic-containers': 'Plastic',
        'tin-containers': 'Tin',
        'closures-seals': 'Closures and seals',
    }
    containers, standalone = [], []
    for c in CATEGORIES:
        if c['id'] == 'warehouse-supplies':
            continue
        current = ''
        if path == cat_url(c):
            current = ' aria-current="page"'
        elif any(path == product_url(p) for p in c['products']):
            current = ' aria-current="true"'
        thumbnail = image_slug(c['products'][0])
        label = container_labels.get(c['id'], c['title'])
        entries = containers if c['id'] in container_labels else standalone
        entries.append(f'<a href="{cat_url(c)}"{current}><img src="/assets/catalogue/{e(thumbnail)}.webp" width="48" height="48" loading="lazy" alt="">{e(label)}</a>')
    current = ' aria-current="page"' if path == '/packaging/' else ''
    state = ' is-current' if active == 'packaging' else ''
    return f'''<details class="packaging-menu{state}">
<summary>Packaging</summary>
<div class="packaging-panel">
<div class="packaging-heading"><span class="eyebrow">Browse by type</span><a href="/packaging/"{current}>All packaging {arrow()}</a></div>
<div class="packaging-links">
<div class="container-families" role="group" aria-labelledby="containers-heading">
<span id="containers-heading">Containers</span>{''.join(containers)}
</div>
<div class="standalone-families">{''.join(standalone)}</div>
</div>
</div></details>'''

def header(active, path):
    links = [('home','/','Home'), ('packaging','/packaging/','Packaging'), ('industries','/industries/','Industries'), ('process','/how-we-work/','How we work'), ('portfolio','/portfolio/','Portfolio'), ('about','/about/','About')]
    items = ''.join(packaging_menu(path, active) if key=='packaging' else '<a href="'+url+'"'+(' aria-current="page"' if key==active else '')+'>'+label+'</a>' for key,url,label in links)
    quote_current = ' aria-current="page"' if active == 'quote' else ''
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="wrap global-nav">
<a class="site-brand" href="/" aria-label="Ludver Packaging home"><img src="/assets/ludver-logo.png" alt="Ludver Packaging — Trusted supply. Brighter tomorrow." width="1010" height="410"></a>
<button class="menu-toggle" type="button" aria-expanded="false" aria-controls="page-navigation" hidden>Menu <span aria-hidden="true">☰</span></button>
<nav class="page-nav" id="page-navigation" aria-label="Main navigation">{items}<a class="nav-quote" href="/quote/"{quote_current}>Request a quote <span class="request-count" hidden>0</span>{arrow()}</a></nav>
</div></header>'''

def footer():
    return '''<footer class="global-footer"><div class="wrap footer-grid"><div><a class="site-brand" href="/" aria-label="Ludver Packaging home"><img src="/assets/ludver-logo.png" alt="Ludver Packaging" width="1010" height="410" loading="lazy"></a><p>Trusted supply. Brighter tomorrow.</p></div><div><strong>Explore</strong><a href="/packaging/">Packaging catalogue</a><a href="/industries/">Industries</a><a href="/portfolio/">Portfolio</a><a href="/how-we-work/">How we work</a><a href="/quote/?family=Equipment%20project">Equipment projects</a></div><div><strong>Resources</strong><a href="/minimums-by-product/">Minimums by Product</a><a href="/faq/">FAQ</a><a href="/china-vs-usa-manufacturing/">China vs USA manufacturing</a><a href="/articles/">Articles</a></div><div><strong>One global company</strong><p>San Francisco, USA<br>Vancouver, Canada<br>Linyi, Shandong, China</p><a href="/about/">About Ludver</a></div></div><div class="wrap footer-base"><small>© <span id="year">2026</span> Ludver Packaging</small><p>Imagery shows illustrative packaging concepts. Materials, specifications and delivery terms are confirmed for each project.</p></div></footer><div class="selection-status" role="status" aria-live="polite"></div>'''

def layout(path, title, description, body, active='packaging', image=None, noindex=False):
    body = body.replace('__GMAIL_FALLBACK__', e(GMAIL_FALLBACK))
    canonical = 'https://ludver.com' + path
    # Use one brand card for shared links, regardless of the on-page product image.
    image = '/assets/ludver-share-logo-v1.png'
    home_styles = '<link rel="stylesheet" href="/assets/featured.css?v=1">' if path == '/' else ''
    html = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><meta name="theme-color" content="#F5F1E8"><meta name="color-scheme" content="light"><title>{e(title)} | Ludver Packaging</title><meta name="description" content="{e(description)}"><link rel="canonical" href="{canonical}"><meta property="og:type" content="website"><meta property="og:title" content="{e(title)} | Ludver Packaging"><meta property="og:description" content="{e(description)}"><meta property="og:url" content="{canonical}"><meta property="og:site_name" content="Ludver Packaging"><meta property="og:image" content="https://ludver.com{image}"><meta property="og:image:secure_url" content="https://ludver.com{image}"><meta property="og:image:type" content="image/png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Ludver Packaging logo — Trusted supply. Brighter tomorrow."><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="https://ludver.com{image}"><meta name="twitter:image:alt" content="Ludver Packaging logo — Trusted supply. Brighter tomorrow."><link rel="icon" href="/assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/assets/styles.css?v={VERSION}"><link rel="stylesheet" href="/assets/catalogue.css?v={VERSION}"><link rel="stylesheet" href="/assets/resources.css?v={VERSION}">{home_styles}<script src="/site-config.js?v={VERSION}" defer></script><script src="/assets/catalogue-data.js?v={VERSION}" defer></script><script src="/assets/request-core.js?v={VERSION}" defer></script><script src="/assets/site.js?v={VERSION}" defer></script>{'<meta name="robots" content="noindex,follow">' if noindex else ''}</head><body id="top">{header(active, path)}<main id="main" tabindex="-1">{body}</main>{footer()}</body></html>'''
    dest = ROOT / ('404.html' if path == '/404.html' else path.lstrip('/') + 'index.html')
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(html + '\n')
    if not noindex:
        PAGES.append(canonical)

def crumbs(items):
    parts = ['<a href="/">Home</a>']
    for label, url in items:
        parts.append(f'<a href="{url}">{e(label)}</a>' if url else f'<span aria-current="page">{e(label)}</span>')
    return '<nav class="wrap breadcrumbs" aria-label="Breadcrumb">' + '<span aria-hidden="true">/</span>'.join(parts) + '</nav>'

def page_intro(eyebrow, title, description, extra=''):
    return f'<div class="wrap page-intro"><div><p class="eyebrow">{e(eyebrow)}</p><h1>{title}</h1></div><div><p class="page-lede">{e(description)}</p>{extra}</div></div>'

def category_card(c):
    return f'<article class="category-tile"><a class="tile-image" href="{cat_url(c)}">{photo(c)}</a><div class="tile-meta"><span>{len(c["products"]):02} example formats</span><span>{arrow()}</span></div><h3><a href="{cat_url(c)}">{e(c["title"])}</a></h3><p>{e(c["description"])}</p><a class="project-link" href="{cat_url(c)}">Explore {e(c["shortTitle"].lower())}{arrow()}</a></article>'

def sample_guidance(p):
    if p.get("sampleCheck"):
        return '<h3>What to check on a sample</h3><p class="body-copy">'+e(p['sampleCheck'])+'</p>'
    return ('<p class="body-copy">Consider the container, closure, label, outer packaging and packing process together. '
            'Request the relevant drawings and supplier documents as part of your project review.</p>')

def product_card(c, p):
    short = p['summary'].split('. ')[0].rstrip('.') + '.'
    search = ' '.join([p['id'],p['name'],p['summary'],p['material'],c['title'],c['shortTitle'],*c.get('searchTerms', []),*p['applications']]).lower()
    return f'''<article class="product-card" data-catalogue-card data-category="{c['id']}" data-name="{e(p['name'])}" data-aliases="{e(p['aliases'])}" data-search="{e(search)}"><a class="product-image" href="{product_url(p)}">{photo(c,p)}</a><div class="product-card-content"><div class="tile-meta"><span>{e(c['shortTitle'])}</span><span>{e(p['id'])}</span></div><h3><a href="{product_url(p)}">{e(p['name'])}</a></h3><p>{e(short)}</p><div class="product-card-actions"><a class="project-link" href="{product_url(p)}">View format{arrow()}</a><button class="add-to-request" type="button" data-add-product="{e(p['id'])}" hidden>Add to request <span aria-hidden="true">+</span></button></div></div></article>'''

def cta(title='A packaging need in mind?', copy='Start with a product, an existing pack or a few formats from the catalogue.'):
    return f'<div class="wrap cta-strip"><div><h2>{title}</h2><p>{copy}</p></div><a class="btn" href="/quote/">Request a factory-direct quote{arrow()}</a></div>'

def bullet_list(values, cls='detail-list'):
    return f'<ul class="{cls}">' + ''.join('<li>'+e(v)+'</li>' for v in values) + '</ul>'

INDUSTRIES = [
    {'id':'food-beverage','name':'Food & beverage','headline':'From the fill to the finished pack.','description':'Containers, closures, pouches and labels considered together for your product, filling process and next production run.','categories':['glass-containers','plastic-containers','tin-containers','closures-seals','pouches-rollstock','labels','cartons-boxes'],'examples':['Food manufacturers and co-packers','Dry foods, ingredients and pantry products','Sauces, spreads and packaged-food brands'],'questions':['Product composition and required shelf life','Fill temperatures, line format and closure requirements','Required food-contact documentation and approval trials','Artwork versions, production quantities and receiving plan']},
    {'id':'beauty-home','name':'Beauty & home','headline':'A consistent family. A considered finish.','description':'Matched packaging components for personal care, candles, home fragrance and gift programs, with formulation compatibility and presentation in view.','categories':['glass-containers','plastic-containers','tin-containers','closures-seals','labels','cartons-boxes'],'examples':['Personal care and beauty brands','Candles and home fragrance','Home products and gifting programs'],'questions':['Formulation, intended use and compatibility testing','Container, closure and liner fit','Colour, decoration, label and carton requirements','Product protection and delivery quantities']},
    {'id':'products-fulfillment','name':'Products & fulfillment','headline':'Protect the product. Simplify the parcel.','description':'Cartons, inserts, protective bags and packing supplies coordinated for the way you pack and ship consumer goods, parts and valuable items.','categories':['cartons-boxes','protective-packaging','warehouse-supplies','labels'],'examples':['Consumer products and ecommerce fulfillment','Industrial parts and component suppliers','Collectibles, gifts and valuable-item shipping'],'questions':['Product size, weight and vulnerable surfaces','Packing sequence, handling and shipping environment','Required protection trials and acceptance criteria','Order quantities, receiving space and replenishment timing']},
]

def industry_cards():
    out=[]
    for n,i in enumerate(INDUSTRIES):
        c = next(c for c in CATEGORIES if c['id']==i['categories'][0])
        out.append(f'<article class="industry-tile"><span class="eyebrow">0{n+1} / {e(i["name"])}</span><h3>{e(i["headline"])}</h3><p>{e(i["description"])}</p><a class="project-link" href="/industries/{i["id"]}/">Explore the application{arrow()}</a></article>')
    return '<div class="industry-grid">'+''.join(out)+'</div>'

# Keep the homepage selection independent of the catalogue's family order.
FEATURED = {
    'LD-T08': 'Double‑lid tea caddy',
    'LD-G10': 'Glass oil bottle',
    'LD-F07': 'Gusseted coffee bag',
    'LD-P06': 'PET spice shaker',
    'LD-B05': 'Paperboard sleeve',
    'LD-R08': 'Multi‑slab mailer',
}

def featured_packaging():
    by_id = {p['id']:(c,p) for c,p in PRODUCTS}
    tiles = []
    for ref, label in FEATURED.items():
        c, p = by_id[ref]
        tiles.append(f'''<a class="spotlight-item" href="{product_url(p)}" aria-label="{e(label)}">
        <div class="spotlight-image">{photo(c,p)}</div>
        <div class="spotlight-label"><span>{e(c['shortTitle'])}</span>{arrow()}</div>
        <h3>{e(label)}</h3></a>''')
    return f'''<section id="featured" class="spotlight rule" aria-labelledby="featured-heading">
    <div class="wrap spotlight-layout"><h2 id="featured-heading">Featured packaging.</h2>
    <div class="spotlight-grid">{''.join(tiles)}</div>
    <a class="project-link" href="/packaging/">Explore all {len(PRODUCTS)} formats{arrow()}</a>
    </div></section>'''

def build():
    hero = (ROOT/'site-source/home-hero.html').read_text()
    body = hero + featured_packaging()
    body += '<section class="section rule"><div class="wrap"><div class="section-head"><div><p class="eyebrow">The packaging catalogue</p><h2>Browse by category.</h2></div><p>Explore glass, plastic and tin containers, flexible packs, cartons and the components that bring them together.</p></div><div class="category-grid home-families">'+''.join(category_card(c) for c in CATEGORIES)+'</div></div></section>'
    body += '<section class="section dark"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Packaging for your industry</p><h2>Built around<br>the way you work.</h2></div><p>From the filling line to the finished parcel, begin with the requirements that matter to your product and operation.</p></div>'+industry_cards()+'</div></section>'
    body += '<section class="section"><div class="wrap section-head"><div><p class="eyebrow">From brief to repeat supply</p><h2>Clear before<br>production begins.</h2></div><div><p>Define the job. Work through materials and samples. Confirm the specification and commercial details, then coordinate production and direct delivery.</p><a class="project-link" href="/how-we-work/">See how we work'+arrow()+'</a></div></div></section>'+cta()
    layout('/', 'Designed around your product. Manufactured by Ludver.', 'Request a factory-direct quote for custom glass, plastic and tin containers, printed pouches, cartons, labels and protective packaging.', body, 'home')

    options=''.join(f'<option value="{c["id"]}">{e(c["title"])}</option>' for c in CATEGORIES)
    body=crumbs([('Packaging',None)])+page_intro('The packaging catalogue','Find your next<br>packaging format.','Browse by family or search for a format. Add your selections to a request, then tell us about your quantities, product and delivery plan.')
    body += '<div class="wrap"><div class="category-pills" aria-label="Packaging families">'+''.join(f'<a href="{cat_url(c)}">{e(c["shortTitle"])}</a>' for c in CATEGORIES)+'</div><p class="catalogue-note">Illustrative format library · Specifications, material suitability and order details are confirmed for your project.</p><form class="catalogue-filters" role="search" aria-label="Filter packaging formats" hidden><label>Search formats<input type="search" name="search" placeholder="Try jars, tins or mailers" autocomplete="off"></label><label>Packaging family<select name="category"><option value="">All packaging families</option>'+options+'</select></label><button class="filter-reset" type="reset">Clear filters</button></form><div class="search-examples" hidden>Try <a href="?search=coffee+bag">coffee bags</a><a href="?search=spice+jar">spice jars</a><a href="?search=graded+card">graded cards</a><a href="?search=zipper+pouch">zipper pouches</a></div><p class="result-count" aria-live="polite">'+str(len(PRODUCTS))+' example formats</p><h2 class="visually-hidden">Packaging formats</h2><div class="product-grid">'+''.join(product_card(c,p) for c,p in PRODUCTS)+'</div><p class="empty-results" hidden>No exact match. <a class="project-link" data-custom-search href="/quote/">Ask us about a custom format ↗</a> or clear your filters.</p></div>'+cta('Can’t see the format you need?','Share a sample, drawing or reference. The catalogue is a starting point for your packaging discussion.')
    layout('/packaging/','Packaging catalogue',f'Explore {len(PRODUCTS)} example formats across glass, plastic, tin, closures, flexible packaging, cartons, labels and protective supplies.',body)

    for c in CATEGORIES:
        body=crumbs([('Packaging','/packaging/'),(c['title'],None)])
        body+=f'<div class="wrap category-hero"><div><p class="eyebrow">Packaging / {e(c["shortTitle"])}</p><h1>{e(c["title"])}</h1><p class="page-lede">{e(c["description"])}</p><div class="actions"><a class="btn" href="/quote/?family={quote(c["title"])}">Discuss your requirements{arrow()}</a></div><p class="micro">Illustrative formats. Your specification and quotation are confirmed for the application.</p></div><div class="category-hero-image">{photo(c,eager=True)}</div></div>'
        heading = e(c['formatsHeading']) if c.get('formatsHeading') else 'A starting point<br>for your product.'
        intro = e(c['intro']) if c.get('formatsHeading') else 'Choose a format to explore the options and questions that shape a useful quotation.'
        body+='<section class="section rule"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Explore the formats</p><h2>'+heading+'</h2></div><p>'+intro+'</p></div><div class="product-grid">'+''.join(product_card(c,p) for p in c['products'])+'</div></div></section>'
        body+='<section class="section muted-section"><div class="wrap two-column"><div><p class="eyebrow">Plan the specification</p><h2>Work through<br>the details.</h2><p class="body-copy">Confirm materials, product fit, samples and any application testing before production.</p></div><div><h3>Useful information to share</h3>'+bullet_list(c['questions'])+'<h3>Materials & components to discuss</h3>'+bullet_list(c['materials'])+'</div></div></section>'+cta()
        layout(cat_url(c),c['title'],c['description'],body,image='/assets/catalogue/category-'+c['id']+'.webp')
        for p in c['products']:
            body=crumbs([('Packaging','/packaging/'),(c['title'],cat_url(c)),(p['name'],None)])
            body+=f'<div class="wrap product-detail-hero"><div class="product-detail-image">{photo(c,p,eager=True)}<p class="image-disclosure">Illustrative packaging concept</p></div><div><p class="eyebrow">{e(c["title"])} / {e(p["id"])}</p><h1>{e(p["name"])}</h1><p class="page-lede">{e(p["summary"])}</p><p class="format-reference">Format reference {e(p["id"])} · Customization by project</p><div class="actions"><button class="btn" type="button" data-add-product="{e(p["id"])}" hidden>Add to request <span aria-hidden="true">+</span></button><a class="btn secondary" href="/quote/?product={quote(p["id"])}">Ask about this format{arrow()}</a></div><p class="micro">Share your quantity and intended use. Exact construction, suitability, samples and delivery terms are agreed in the quotation.</p></div></div>'
            body+='<section class="section rule"><div class="wrap detail-columns"><div><p class="eyebrow">Make it fit</p><h2>Options to<br>work through.</h2>'+bullet_list(p['options'])+'</div><div><p class="eyebrow">Prepare your brief</p><h2>Questions<br>to begin with.</h2>'+bullet_list(p['quoteQuestions'])+'</div></div></section>'
            body+='<section class="section muted-section"><div class="wrap two-column"><div><p class="eyebrow">Application & materials</p><h2>Consider the<br>whole pack.</h2></div><div><h3>Applications to discuss</h3>'+bullet_list(p['applications'])+'<h3>Material</h3><p class="body-copy">'+e(p['material'])+'</p>'+sample_guidance(p)+'</div></div></section>'
            related=related_formats(c,p,PRODUCTS)
            body+='<section class="section"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Pairings & alternatives</p><h2>Build your packaging set.</h2></div><div><p>Explore these formats together. We’ll check dimensions, fit and materials with you before production.</p><a class="project-link" href="'+cat_url(c)+'">All '+e(c['title'].lower())+arrow()+'</a></div></div><div class="product-grid related-grid">'+''.join(product_card(k,x) for k,x in related)+'</div></div></section>'
            layout(product_url(p),p['name'],p['summary'].split('. ')[0]+'.',body,image='/assets/catalogue/'+image_slug(p)+'.webp')

    body=crumbs([('Industries',None)])+page_intro('Packaging for your industry','Start with<br>your application.','Packaging works best when product, process and delivery requirements are considered together.')+'<section class="section rule"><div class="wrap"><h2 class="visually-hidden">Explore applications</h2>'+industry_cards()+'</div></section>'+cta()
    layout('/industries/','Packaging by industry','Packaging for food manufacturers, co-packers, beauty and home brands, consumer products and fulfillment operations.',body,'industries')
    for i in INDUSTRIES:
        cats=[c for c in CATEGORIES if c['id'] in i['categories']]
        body=crumbs([('Industries','/industries/'),(i['name'],None)])+page_intro(i['name'],e(i['headline']),i['description'],f'<a class="project-link" href="/quote/?industry={quote(i["name"])}">Discuss your packaging{arrow()}</a>')
        body+='<section class="section rule"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Components that work together</p><h2>Explore the<br>packaging families.</h2></div><p>Begin with the formats you need, then work through the interfaces and specifications that connect them.</p></div><div class="category-grid">'+''.join(category_card(c) for c in cats)+'</div></div></section>'
        body+='<section class="section muted-section"><div class="wrap two-column"><div><p class="eyebrow">Built around the application</p><h2>Bring the right<br>questions forward.</h2>'+bullet_list(i['examples'])+'</div><div><h3>Your project brief</h3>'+bullet_list(i['questions'])+'</div></div></section>'+cta()
        layout('/industries/'+i['id']+'/',i['name']+' packaging',i['description'],body,'industries')

    steps=[('Define the job.','Share your product, existing packaging, quantities, target delivery and receiving location.'),('Work through the fit.','Compare materials and constructions. Agree the sample, drawing and application checks your packaging needs.'),('Confirm the details.','Approve the specification, artwork, quotation, payment terms and production milestones.'),('Deliver. Then repeat.','Coordinate direct shipment to your agreed location or logistics partner, with a plan for the next production run.')]
    body=crumbs([('How we work',None)])+page_intro('From brief to repeat supply','A clear brief.<br>A practical plan.','Good packaging starts with knowing what needs to work: for your product, your process and the people receiving it.')
    body+='<section class="section dark"><div class="wrap workflow-steps">'+''.join(f'<article><span class="eyebrow">0{n+1}</span><div><h2>{name}</h2><p>{copy}</p></div></article>' for n,(name,copy) in enumerate(steps))+'</div></section>'
    body+='<section class="section"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Practical questions</p><h2>Know the details<br>before the run.</h2></div><p>Order quantities, production timing, testing and delivery terms are agreed for each project.</p></div><div class="faq-grid">'
    faqs=[('What are the minimum order quantities?','They depend on material, construction, printing and production route. Share your quantity per order and annual usage so the quotation can reflect a workable production lot.'),('Can you work from existing packaging?','Yes. A current sample, drawing or specification is a useful starting point. Changes need fit, performance and artwork approval before production.'),('Where does the packaging ship?','To your agreed receiving location, co-packer or logistics partner. Receiving appointments, unloading and storage capacity are part of the delivery plan.'),('What technical information should we provide?','Share the contents, filling and storage conditions, line requirements and intended use. Required supplier documentation, application trials and approval responsibilities are agreed for the specific pack.'),('Can I request several components?','Yes. Add formats to your request and include quantities for each. We can discuss how containers, closures, labels, cartons and protective components fit the same program.'),('How are machinery projects handled?','Equipment needs its own scope, operating requirements, acceptance tests and service plan. Include your product, production process and target output in an equipment enquiry.')]
    body+=''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in faqs)+'</div></div></section>'+cta()
    layout('/how-we-work/','How we work','From packaging brief and sample review to agreed specifications, direct delivery and repeat production.',body,'process')

    body=crumbs([('About',None)])+page_intro('About Ludver','One company.<br>Connected across borders.','We manufacture custom packaging and coordinate the components that go with it. Our teams in San Francisco, Vancouver and Linyi work with you from first sample to repeat order.')
    body+='<section class="section rule"><div class="wrap two-column"><div><p class="eyebrow">Packaging, considered together</p><h2>Your product.<br>Your process.<br>Your next run.</h2></div><div class="body-copy"><p>We coordinate glass, plastic and tin containers, closures, flexible packaging, labels, cartons and protective supplies around the requirements of your business.</p><p>Start with one component or a connected packaging program. We work through the fit, material options and commercial details with you, then agree the production and direct-delivery plan.</p><p>Our catalogue shows example formats to start that conversation. The final packaging specification is built around your product and application.</p></div></div></section>'
    body+='<section class="section muted-section" id="offices"><div class="wrap"><p class="eyebrow">Our offices</p><div class="office-grid">'+''.join(f'<article><span class="eyebrow">{country}</span><h2>{city}</h2><p>{region}</p></article>' for country,city,region in [('United States','San Francisco','California, USA'),('Canada','Vancouver','British Columbia, Canada'),('China','Linyi','Shandong, China')])+'</div></div></section>'+cta()
    layout('/about/','About Ludver','One global packaging company with offices in San Francisco, Vancouver and Linyi, Shandong.',body,'about')

    family_options=''.join(f'<option>{e(c["title"])}</option>' for c in CATEGORIES)
    body=crumbs([('Request a quote',None)])+page_intro('Request a factory-direct quote','What are<br>you packing?','Start with a product or a few formats. You’ll review the request here, then send it from your email app.')
    body+='''<section class="section rule"><div class="wrap quote-layout"><aside class="request-panel"><div class="request-panel-heading"><div><p class="eyebrow">Your selected formats</p><h2>Build the brief.</h2></div><span class="request-total">0</span></div><div id="request-items"></div><div class="request-empty"><p>No formats selected yet. You can still tell us what you need, or explore the catalogue first.</p><a class="project-link" href="/packaging/">Browse packaging <span aria-hidden="true">↗</span></a></div><p class="selection-help">Your selections and draft form fields are saved in this browser tab so you can keep browsing. You can clear the saved fields below. The website sends no enquiry; review and send the email draft to contact us.</p></aside><div><form id="briefForm" hidden aria-describedby="enquiry-note"><div class="form-grid"><label>Company <span class="required">(required)</span><input name="company" autocomplete="organization" maxlength="100" required></label><label>Packaging focus <span class="required">(required)</span><select name="family" required><option value="">Choose a packaging family</option><option>My selected formats</option>'''+family_options+'''<option>Several components / not sure yet</option><option>Equipment project</option></select></label><label>Quantity per order<input name="quantity" maxlength="70" placeholder="Estimate, or add per format"></label><label>Estimated annual usage<input name="annual_usage" maxlength="70" placeholder="Optional estimate"></label><label class="full">Delivery city & country <span class="required">(required)</span><input name="destination" maxlength="120" required placeholder="City, country and postal code"></label><label>Target delivery<input name="timing" maxlength="70" placeholder="Month or target date"></label><label>Preferred quote currency<select name="currency"><option>No preference</option><option>USD</option><option>CAD</option><option>Another currency (add below)</option></select></label><label class="full">Product & project details<textarea name="details" maxlength="1500" placeholder="What are you packing? Include dimensions, filling conditions, current packaging, finishes or the problem to solve."></textarea></label></div><p class="help" id="enquiry-note">Open a draft with your brief and selected formats. Review it, attach references and send it from your email account to contact us. This website does not submit the form or upload files.</p><div class="form-actions"><button class="btn" type="submit" name="channel" value="gmail">Open Gmail draft <span aria-hidden="true">↗</span></button><button class="draft-alternative" type="submit" name="channel" value="mailto">Use my email app</button></div><p class="status" id="status" role="status" aria-live="polite"></p></form><div class="direct-contact"><p>Prefer to start with a conversation?</p><a class="project-link" data-enquiry href="__GMAIL_FALLBACK__" target="_blank" rel="noopener noreferrer">Open a blank Gmail draft <span aria-hidden="true">↗</span></a></div><noscript><p>The guided request list needs JavaScript. Use the blank Gmail draft link to share the format names or references, quantities, destination and timing.</p></noscript></div></div></section>'''
    layout('/quote/','Request a packaging quote','Prepare a Ludver packaging brief with selected formats, quantities, customization and delivery requirements.',body,'quote')
    body=page_intro('Page not found','Let’s find<br>your packaging.','This page may have moved. Browse the catalogue or tell us what you need.','<a class="btn" href="/packaging/">Explore packaging '+arrow()+'</a>')
    layout('/404.html','Page not found','Find Ludver packaging formats and project enquiries.',body,noindex=True)
    (ROOT/'assets/catalogue-data.js').write_text('window.LUDVER_CATALOGUE = '+json.dumps(DATA,ensure_ascii=False,separators=(',',':'))+';\n')
    build_resources(layout, crumbs, page_intro, product_card, PRODUCTS)
    sitemap='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+url+'</loc></url>' for url in PAGES)+'</urlset>\n'
    (ROOT/'sitemap.xml').write_text(sitemap)
    print(f'Built {len(PAGES)} indexable pages, one custom 404, {len(CATEGORIES)} families and {len(PRODUCTS)} formats.')

if __name__ == '__main__':
    assert CATEGORIES and PRODUCTS
    assert len({c['id'] for c in CATEGORIES}) == len(CATEGORIES)
    assert len({p['id'] for _,p in PRODUCTS}) == len(PRODUCTS)
    assert len({p['slug'] for _,p in PRODUCTS}) == len(PRODUCTS)
    assert all(re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', item) for item in [c['id'] for c in CATEGORIES]+[p['slug'] for _,p in PRODUCTS])
    build()
