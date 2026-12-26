#!/usr/bin/env python3
"""Build Ludver's static, GitHub Pages-compatible catalogue. Python stdlib only."""
from pathlib import Path
from html import escape
from urllib.parse import quote, urlencode
import json
import re
from resources import build_resources, related_formats, LUDVER_PROJECTS
import seo
import tin_gallery
import tin_guide
import flexible as flex
from offices import OFFICES
from legal_pages import build_legal_pages

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / 'catalogue-data.json').read_text())
CATEGORIES = DATA['categories']
PRODUCTS = [(c, p) for c in CATEGORIES for p in c['products']]
VERSION = 'flex-20261219'
FLEX = [c for c in CATEGORIES if c['id'] in flex.IDS]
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
    containers, flexible, standalone = [], [], []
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
        entries = containers if c['id'] in container_labels else flexible if c in FLEX else standalone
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
<div class="container-families" role="group" aria-labelledby="flex-heading">
<a id="flex-heading" href="{flex.HUB}">Flexible Packaging &amp; Labels {arrow()}</a>{''.join(flexible)}
</div>
<div class="standalone-families">{''.join(standalone)}</div>
</div>
</div></details>'''

def site_brand(*, lazy=False):
    loading = ' loading="lazy"' if lazy else ''
    return (f'<a class="site-brand" href="/" aria-label="Ludver Packaging home">'
            f'<img src="{seo.LOGO}" alt="Ludver Packaging" width="980" height="340"{loading}></a>')

def header(active, path):
    links = [('home','/','Home'), ('packaging','/packaging/','Packaging'), ('industries','/industries/','Industries'), ('process','/how-we-work/','How we work'), ('portfolio','/portfolio/','Portfolio'), ('about','/about/','About')]
    items = ''.join(packaging_menu(path, active) if key=='packaging' else '<a href="'+url+'"'+(' aria-current="page"' if key==active else '')+'>'+label+'</a>' for key,url,label in links)
    quote_current = ' aria-current="page"' if active == 'quote' else ''
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="wrap global-nav">
{site_brand()}
<button class="menu-toggle" type="button" aria-expanded="false" aria-controls="page-navigation" hidden>Menu <span aria-hidden="true">☰</span></button>
<nav class="page-nav" id="page-navigation" aria-label="Main navigation">{items}<a class="nav-quote" href="/quote/"{quote_current}>Request a quote <span class="request-count" hidden>0</span>{arrow()}</a></nav>
</div></header>'''

def office_email(office):
    email = e(office.email)
    return f'<a class="office-email" href="mailto:{email}">{email}</a>'

def office_card(office):
    lines = '<br>'.join(e(line) for line in office.mailing_lines)
    return (f'<article id="{office.anchor}"><h2>{e(office.city)}</h2>'
            f'<address><span>{lines}</span>{office_email(office)}</address></article>')

def footer():
    contacts = ''.join(
        f'<div class="footer-office"><a href="/about/#{office.anchor}">{e(office.city)}, {e(office.country)}</a>'
        f'{office_email(office)}</div>' for office in OFFICES)
    return f'''<footer class="global-footer"><div class="wrap footer-grid"><div>{site_brand(lazy=True)}<p>Trusted supply. Brighter tomorrow.</p></div><div><strong>Explore</strong><a href="/packaging/">Packaging catalogue</a><a href="/quote/?mode=match">Match my packaging</a><a href="/industries/">Industries</a><a href="/portfolio/">Portfolio</a><a href="/how-we-work/">How we work</a><a href="/about/">About Ludver</a><a href="/quote/?family=Equipment%20project">Equipment projects</a></div><div><strong>Resources</strong><a href="/minimums-by-product/">Minimums by Product</a><a href="/faq/">FAQ</a><a href="/china-vs-usa-manufacturing/">China vs USA manufacturing</a><a href="/articles/">Articles</a></div><div class="footer-offices"><strong>Our offices</strong>{contacts}</div></div><div class="wrap footer-base"><div class="footer-legal"><small>© <span id="year">2026</span> Ludver Packaging</small><nav aria-label="Legal"><a href="/privacy-policy/">Privacy Policy</a><a href="/terms-and-conditions/">Terms &amp; Conditions</a><button type="button" data-privacy-settings hidden>Cookie settings</button></nav></div><p>Photos and illustrations show packaging examples. Materials, specifications and delivery terms are confirmed for each project.</p></div></footer><div class="selection-status" role="status" aria-live="polite"></div>'''

CONSENT = '''<aside class="privacy-choice" aria-label="Analytics choices" hidden>
    <div class="wrap"><p>May we use Google Analytics cookies to measure page visits and quote activity? <a href="/privacy-policy/#analytics">Privacy details</a></p>
    <div><button type="button" data-decision="deny">Decline</button><button type="button" data-decision="allow">Allow analytics</button></div></div>
</aside>'''

def layout(path, title, description, body, active='packaging', image=None, noindex=False):
    body = body.replace('__GMAIL_FALLBACK__', e(GMAIL_FALLBACK))
    canonical = 'https://ludver.com' + path
    # Use one brand card for shared links, regardless of the on-page product image.
    image = '/assets/ludver-share-logo-v2.png'
    studio_assets = ('<link rel="stylesheet" href="/assets/label-studio.css?v=1"><script defer src="/assets/label-studio.js?v=1"></script>'
                     if path == '/packaging/labels/studio/' else '')
    tin_style = '<link rel="stylesheet" href="/assets/tins.css?v=2">' if path == '/packaging/tin-containers/' else ''
    resource_version = VERSION + '-portfolio-14' if path == '/portfolio/' else VERSION
    home_styles = '<link rel="stylesheet" href="/assets/featured.css?v=1">' if path == '/' else ''
    analytics = '' if noindex else f'<script src="/assets/analytics.js?v={VERSION}" defer></script>'
    html = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="referrer" content="strict-origin">{seo.company() if path == '/' else ''}<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><meta name="theme-color" content="#F5F1E8"><meta name="color-scheme" content="light"><title>{e(title)} | Ludver Packaging</title><meta name="description" content="{e(description)}"><link rel="canonical" href="{canonical}"><meta property="og:type" content="website"><meta property="og:title" content="{e(title)} | Ludver Packaging"><meta property="og:description" content="{e(description)}"><meta property="og:url" content="{canonical}"><meta property="og:site_name" content="Ludver Packaging"><meta property="og:image" content="https://ludver.com{image}"><meta property="og:image:secure_url" content="https://ludver.com{image}"><meta property="og:image:type" content="image/png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Ludver Packaging logo"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="https://ludver.com{image}"><meta name="twitter:image:alt" content="Ludver Packaging logo"><link rel="icon" href="/assets/favicon.svg?v=2" type="image/svg+xml" sizes="any"><link rel="apple-touch-icon" sizes="180x180" href="/assets/apple-touch-icon.png"><link rel="stylesheet" href="/assets/styles.css?v={VERSION}"><link rel="stylesheet" href="/assets/catalogue.css?v={VERSION}"><link rel="stylesheet" href="/assets/resources.css?v={resource_version}">{home_styles}{tin_style}<link rel="stylesheet" href="/assets/flexible.css?v={VERSION}"><script src="/site-config.js?v={VERSION}" defer></script><script src="/assets/catalogue-data.js?v={VERSION}" defer></script><script src="/assets/request-core.js?v={VERSION}" defer></script>{analytics}<script src="/assets/site.js?v={VERSION}" defer></script>{studio_assets}{'<meta name="robots" content="noindex,follow">' if noindex else ''}</head><body id="top">{header(active, path)}{'' if noindex else CONSENT}<main id="main" tabindex="-1">{body}</main>{footer()}</body></html>'''
    dest = ROOT / ('404.html' if path == '/404.html' else path.lstrip('/') + 'index.html')
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(html + '\n')
    if not noindex:
        PAGES.append(canonical)

def crumbs(items):
    parts = ['<a href="/">Home</a>']
    for label, url in items:
        parts.append(f'<a href="{url}">{e(label)}</a>' if url else f'<span aria-current="page">{e(label)}</span>')
    return '<nav class="wrap breadcrumbs" aria-label="Breadcrumb">' + '<span aria-hidden="true">/</span>'.join(parts) + '</nav>' + seo.hierarchy(items)

def page_intro(eyebrow, title, description, extra=''):
    return f'<div class="wrap page-intro"><div><p class="eyebrow">{e(eyebrow)}</p><h1>{title}</h1></div><div><p class="page-lede">{e(description)}</p>{extra}</div></div>'

def category_card(c):
    return f'<article class="category-tile"><a class="tile-image" href="{cat_url(c)}">{photo(c)}</a><div class="tile-meta"><span>{len(c["products"]):02} example formats</span><span>{arrow()}</span></div><h3><a href="{cat_url(c)}">{e(c["title"])}</a></h3><p>{e(c["description"])}</p><a class="project-link" href="{cat_url(c)}">Explore {e(c["shortTitle"].lower())}{arrow()}</a></article>'

def example_photo(view):
    return f'<img src="/assets/examples/{e(view["file"])}" width="{int(view["width"])}" height="{int(view["height"])}" alt="{e(view["alt"])}" decoding="async">'

def family_photo(category):
    view = category.get('heroView')
    if not view:
        return photo(category, eager=True)
    return example_photo(view) + f'<p class="image-disclosure">{e(view["caption"])}</p>'

def gallery(c, p):
    # Extra views are optional. The product concept remains available in every gallery.
    views = p.get("views", [])
    concept = photo(c, p, eager=True)
    caption = "Illustrative packaging concept"
    if not views:
        return f'<div class="product-detail-image">{concept}<p class="image-disclosure">{caption}</p></div>'
    slides = [(concept, caption)]
    for view in views:
        slides.append((example_photo(view), view["caption"]))
    if p.get("leadWithExample"):
        slides = slides[1:] + slides[:1]
    thumbs = ''.join(f'<button type="button" aria-pressed="{str(i == 0).lower()}" aria-label="Show {e(label)}" data-caption="{e(label)}">{img}</button>' for i,(img,label) in enumerate(slides))
    return f'''<div class="product-detail-image" data-gallery>
        <div class="gallery-stage">{slides[0][0]}</div>
        <div class="gallery-bar"><div class="gallery-choices" role="group" aria-label="Product views" hidden>{thumbs}</div>
        <p aria-live="polite" class="image-disclosure">{e(slides[0][1])}</p></div></div>'''

def product_intro(c,p):
    ref = e(p['id'])
    return f'''<div class="wrap product-detail-hero">
      {gallery(c,p)}
      <div class="product-intro">
        <p class="eyebrow">{e(c["title"])} / {ref}</p>
        <h1>{e(p["name"])}</h1>
        <p class="page-lede">{e(p["summary"])}</p>
        {flex.planner(p)}<div class="fit-check"><h3>What to check on a sample</h3><p>{e(p['sampleCheck'])}</p></div>
        <div class="actions">
          <a class="btn" href="/quote/?product={ref}&amp;mode=new">Request a quote {arrow()}</a>
          <a class="btn secondary" href="/quote/?product={ref}&amp;mode=match">Match my packaging {arrow()}</a>
        </div>
        <button type="button" class="save-format" data-add-product="{ref}" hidden>Add to request +</button>
      </div>
    </div>'''

def product_card(c, p):
    short = p['summary'].split('. ')[0].rstrip('.') + '.'
    search = ' '.join([p['id'],p['name'],p['summary'],p['material'],c['title'],c['shortTitle'],*c.get('searchTerms', []),*p['applications']]).lower()
    if 'measures' in p:
        search += ' flexible packaging ' + ' '.join(p['materials'] + [flex.FEATURES[v] for v in p['features']]).lower()
    details = '<div class="card-spec">' + e(' · '.join(p['materials'][:3])) + (' + more' if len(p['materials'])>3 else '') + '</div>' if 'measures' in p else ''
    return f'''<article class="product-card" data-catalogue-card data-category="{c['id']}" data-materials="{e("|".join(p.get('materials',[])))}" data-features="{e("|".join(p.get('features',[])))}" data-name="{e(p['name'])}" data-aliases="{e(p['aliases'])}" data-search="{e(search)}"><a class="product-image" href="{product_url(p)}">{photo(c,p)}</a><div class="product-card-content"><div class="tile-meta"><span>{e(c['shortTitle'])}</span><span>{e(p['id'])}</span></div><h3><a href="{product_url(p)}">{e(p['name'])}</a></h3><p>{e(short)}</p>{details}<div class="product-card-actions"><a class="project-link" href="{product_url(p)}">View format{arrow()}</a><button class="add-to-request" type="button" data-add-product="{e(p['id'])}" hidden>Add to request <span aria-hidden="true">+</span></button></div></div></article>'''

def cta(title='A packaging need in mind?', copy='Start with a product, an existing pack or a few formats from the catalogue.'):
    return f'<div class="wrap cta-strip"><div><h2>{title}</h2><p>{copy}</p></div><a class="btn" href="/quote/">Request a factory-direct quote{arrow()}</a></div>'

def bullet_list(values, cls='detail-list'):
    return f'<ul class="{cls}">' + ''.join('<li>'+e(v)+'</li>' for v in values) + '</ul>'

INDUSTRIES = [
    {'id':'food-beverage','name':'Food & beverage','headline':'Custom food packaging for brands and co-packers','description':'Containers, closures, pouches and labels considered together for your product, filling process and next production run.','categories':['glass-containers','plastic-containers','tin-containers','closures-seals',*flex.IDS,'cartons-boxes'],'examples':['Food manufacturers and co-packers','Dry foods, ingredients and pantry products','Sauces, spreads and packaged-food brands'],'questions':['Product composition and required shelf life','Fill temperatures, line format and closure requirements','Required food-contact documentation and approval trials','Artwork versions, production quantities and receiving plan']},
    {'id':'beauty-home','name':'Beauty & home','headline':'Packaging for beauty and home fragrance','description':'Matched packaging components for personal care, candles, home fragrance and gift programs, with formulation compatibility and presentation in view.','categories':['glass-containers','plastic-containers','tin-containers','closures-seals','labels','sleeves-bands','pouches-rollstock','cartons-boxes'],'examples':['Personal care and beauty brands','Candles and home fragrance','Home products and gifting programs'],'questions':['Formulation, intended use and compatibility testing','Container, closure and liner fit','Colour, decoration, label and carton requirements','Product protection and delivery quantities']},
    {'id':'products-fulfillment','name':'Products & fulfillment','headline':'Protective packaging for shipping and fulfillment','description':'Cartons, inserts, protective bags and packing supplies coordinated for the way you pack and ship consumer goods, parts and valuable items.','categories':['cartons-boxes','protective-packaging','warehouse-supplies','labels'],'examples':['Consumer products and ecommerce fulfillment','Industrial parts and component suppliers','Collectibles, gifts and valuable-item shipping'],'questions':['Product size, weight and vulnerable surfaces','Packing sequence, handling and shipping environment','Required protection trials and acceptance criteria','Order quantities, receiving space and replenishment timing']},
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
    locations = ' · '.join(e(office.city) for office in OFFICES)
    hero = (ROOT/'site-source/home-hero.html').read_text().replace('__OFFICE_CITIES__', locations)
    body = hero + featured_packaging()
    home_tiles = ''.join(category_card(c) for c in CATEGORIES[:CATEGORIES.index(FLEX[0])])
    home_tiles += f'<article class="category-tile"><a class="tile-image" href="{flex.HUB}">{photo(FLEX[0])}</a><div class="tile-meta"><span>{sum(len(c["products"]) for c in FLEX)} example formats</span>{arrow()}</div><h3><a href="{flex.HUB}">{e(flex.TITLE)}</a></h3><div class="flex-home">'+''.join(f'<a href="{cat_url(c)}">{e(c["title"])}</a>' for c in FLEX)+'</div></article>'
    home_tiles += ''.join(category_card(c) for c in CATEGORIES[CATEGORIES.index(FLEX[-1])+1:])
    body += '<section class="section rule"><div class="wrap"><div class="section-head"><div><p class="eyebrow">The packaging catalogue</p><h2>Browse by category.</h2></div><p>Explore glass, plastic and tin containers, flexible packs, cartons and the components that bring them together.</p></div><div class="category-grid home-families">'+home_tiles+'</div></div></section>'
    body += '<section class="section dark"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Packaging for your industry</p><h2>Built around<br>the way you work.</h2></div><p>From the filling line to the finished parcel, begin with the requirements that matter to your product and operation.</p></div>'+industry_cards()+'</div></section>'
    body += '<section class="section"><div class="wrap section-head"><div><p class="eyebrow">From brief to repeat supply</p><h2>Clear before<br>production begins.</h2></div><div><p>Browse <a href="/portfolio/">recent packaging projects</a> for examples of printed labels, pouches and boxes. We’ll work through samples and specifications with you before production.</p><a class="project-link" href="/how-we-work/">See how we work'+arrow()+'</a></div></div></section>'+cta()
    layout('/', 'Custom Packaging for Food and Consumer Brands', 'Request a factory-direct quote for custom glass, plastic and tin containers, printed pouches, cartons, labels and protective packaging.', body, 'home')

    options=''.join(f'<option value="{c["id"]}">{e(c["title"])}</option>' for c in CATEGORIES)
    body=crumbs([('Packaging',None)])+page_intro('The packaging catalogue','Find your next<br>packaging format.','Browse by family or search for a format. Add your selections to a request, then tell us about your quantities, product and delivery plan.', '<a class="project-link" href="/quote/?mode=match">Match my packaging '+arrow()+'</a>')
    pills=''.join(f'<a href="{cat_url(c)}">{e(c["title"] if c in FLEX else c["shortTitle"])}</a>' for c in CATEGORIES)
    body += f'<div class="wrap"><div class="category-pills">{pills}</div><p class="catalogue-note"><a href="{flex.HUB}">Filter Flexible Packaging &amp; Labels by material and attribute ↗</a></p><h2 class="visually-hidden">Packaging formats</h2>'+flex.directory(CATEGORIES,product_card,options)+'</div>'+cta()
    studio = crumbs([('Packaging','/packaging/'), ('Labels','/packaging/labels/'), ('Label Studio',None)])
    layout('/packaging/labels/studio/', 'Label Studio | Custom label quote request',
           'Preview a custom label on a jar, compare materials and finishes, and prepare an illustrated quote request with quantities and roll specifications.',
           studio + (ROOT/'site-source/label-studio.html').read_text())
    layout(flex.HUB,flex.TITLE,'Compare custom labels, sleeves, bands, pouches, bags and rollstock by material, finish and application. Find measurement examples for each format.',crumbs([('Packaging','/packaging/'),(flex.TITLE,None)])+flex.landing(FLEX,product_card)+cta())
    layout('/packaging/','Custom Packaging Catalogue',f'Explore {len(PRODUCTS)} example formats across glass, plastic, tin, closures, flexible packaging, cartons, labels and protective supplies.',body)

    for c in CATEGORIES:
        trail=[('Packaging','/packaging/')]
        if c in FLEX:
            trail.append((flex.TITLE,flex.HUB))
        body=crumbs(trail+[(c['title'],None)])
        if c in FLEX:
            body+=flex.family(c,FLEX,product_card,family_photo)+cta()
        else:
            body+=f'<div class="wrap category-hero"><div><p class="eyebrow">Packaging / {e(c["shortTitle"])}</p><h1>{e(c["title"])}</h1><p class="page-lede">{e(c["description"])}</p><div class="actions"><a class="btn" href="/quote/?family={quote(c["title"])}">Discuss your requirements{arrow()}</a><a class="btn secondary" href="/quote/?mode=match&amp;family={quote(c["title"])}">Match my packaging {arrow()}</a></div><p class="micro">Illustrative formats. Your specification and quotation are confirmed for the application.</p></div><div class="category-hero-image">{family_photo(c)}</div></div>'
            if c['id'] == 'tin-containers':
                body += """<nav class="wrap tin-nav" aria-label="Tin guide">
                  <a href="#tin-sizes">Size finder</a><a href="#tin-formats">Formats</a>
                  <a href="#tin-designs">Design gallery</a><a href="#tin-finishes">Printing &amp; finishes</a>
                  <a href="#tin-minimums">Order minimums</a><a href="#tin-faq">Tin FAQ</a>
                </nav>""" + tin_guide.finder()
            format_id = ' id="tin-formats"' if c['id'] == 'tin-containers' else ''
            heading = e(c['formatsHeading']) if c.get('formatsHeading') else 'A starting point<br>for your product.'
            intro = e(c['intro']) if c.get('formatsHeading') else 'Choose a format to explore the options and questions that shape a useful quotation.'
            body+='<section'+format_id+' class="section rule"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Explore the formats</p><h2>'+heading+'</h2></div><p>'+intro+'</p></div><div class="product-grid">'+''.join(product_card(c,p) for p in c['products'])+'</div></div></section>'
            if c['id'] == 'tin-containers':
                body += tin_gallery.render() + tin_guide.guide()
            body+='<section class="section muted-section"><div class="wrap two-column"><div><p class="eyebrow">Plan the specification</p><h2>Work through<br>the details.</h2><p class="body-copy">Confirm materials, product fit, samples and any application testing before production.</p>'+seo.advice(seo.FAMILIES[c['id']])+'</div><div><h3>Useful information to share</h3>'+bullet_list(c['questions'])+'<h3>Materials & components to discuss</h3>'+bullet_list(c['materials'])+'</div></div></section>'+cta()
        layout(cat_url(c),*seo.FAMILIES[c['id']][:2],body,image='/assets/catalogue/category-'+c['id']+'.webp')
        for p in c['products']:
            body=crumbs(trail+[(c['title'],cat_url(c)),(p['name'],None)])
            body+=product_intro(c,p)
            body+=f'''<section class="section muted-section"><div class="wrap detail-columns">
              <div><p class="eyebrow">Specification</p><h2>Choose the details.</h2>
              {bullet_list(p["options"])}<h3>Material</h3><p class="body-copy">{e(p["material"])}</p>
              <h3>Common uses</h3>{bullet_list(p["applications"])}{seo.format_links(c, p, LUDVER_PROJECTS)}</div>
              <div><p class="eyebrow">Your quote</p><h2>What to share.</h2>
              {bullet_list(p["quoteQuestions"])}
              <h3>Have a sample?</h3><p class="body-copy">Send a photo or drawing along with the details you want to keep. We’ll check the closest available options and flag any new tooling.</p>
              <a class="project-link" href="/quote/?product={e(p["id"])}&amp;mode=match">Match my packaging {arrow()}</a></div>
            </div></section>'''
            related=related_formats(c,p,PRODUCTS)
            body+='<section class="section"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Pairings & alternatives</p><h2>Build your packaging set.</h2></div><div><p>Explore these formats together. We’ll check dimensions, fit and materials with you before production.</p><a class="project-link" href="'+cat_url(c)+'">All '+e(c['title'].lower())+arrow()+'</a></div></div><div class="product-grid related-grid">'+''.join(product_card(k,x) for k,x in related)+'</div></div></section>'
            metadata = seo.FORMAT_COPY.get(p['id'][3:]) or ('Custom ' + p['name'],p['summary'])
            layout(product_url(p),*metadata,body,image='/assets/catalogue/'+image_slug(p)+'.webp')

    body=crumbs([('Industries',None)])+page_intro('Packaging for your industry','Start with<br>your application.','Packaging works best when product, process and delivery requirements are considered together.')+'<section class="section rule"><div class="wrap"><h2 class="visually-hidden">Explore applications</h2>'+industry_cards()+'</div></section>'+cta()
    layout('/industries/','Packaging by industry','Packaging for food manufacturers, co-packers, beauty and home brands, consumer products and fulfillment operations.',body,'industries')
    for i in INDUSTRIES:
        cats=[c for c in CATEGORIES if c['id'] in i['categories']]
        body=crumbs([('Industries','/industries/'),(i['name'],None)])+page_intro(i['name'],e(i['headline']),seo.INDUSTRIES[i['id']][1],f'<a class="project-link" href="/quote/?industry={quote(i["name"])}">Discuss your packaging{arrow()}</a>')
        body+='<section class="section rule"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Components that work together</p><h2>Explore the<br>packaging families.</h2></div><p>Begin with the formats you need, then work through the interfaces and specifications that connect them.</p></div><div class="category-grid">'+''.join(category_card(c) for c in cats)+'</div></div></section>'
        body+='<section class="section muted-section"><div class="wrap two-column"><div><p class="eyebrow">Built around the application</p><h2>Bring the right<br>questions forward.</h2>'+bullet_list(i['examples'])+seo.advice(seo.INDUSTRIES[i['id']])+'</div><div><h3>Your project brief</h3>'+bullet_list(i['questions'])+'</div></div></section>'+cta()
        layout('/industries/'+i['id']+'/',*seo.INDUSTRIES[i['id']][:2],body,'industries')

    steps=[('Define the job.','Share your product, existing packaging, quantities, target delivery and receiving location.'),('Work through the fit.','Compare materials and constructions. Agree the sample, drawing and application checks your packaging needs.'),('Confirm the details.','Approve the specification, artwork, quotation, payment terms and production milestones.'),('Deliver. Then repeat.','Coordinate direct shipment to your agreed location or logistics partner, with a plan for the next production run.')]
    body=crumbs([('How we work',None)])+page_intro('From brief to repeat supply','A clear brief.<br>A practical plan.','Our packaging teams plan each component around your product, your process and the people receiving it.', f'<a class="project-link" href="/about/#offices">Find our offices{arrow()}</a>')
    body+='<section class="section dark"><div class="wrap workflow-steps">'+''.join(f'<article><span class="eyebrow">0{n+1}</span><div><h2>{name}</h2><p>{copy}</p></div></article>' for n,(name,copy) in enumerate(steps))+'</div></section>'
    body+='<section class="section"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Practical questions</p><h2>Know the details<br>before the run.</h2></div><p>See the <a href="/faq/">packaging FAQ</a> for questions about samples and production, or <a href="/minimums-by-product/">compare minimum order quantities</a> by format.</p></div><div class="faq-grid">'
    faqs=[('What are the minimum order quantities?','Minimums depend on the material, construction, printing and production route. Share your quantity per order and annual usage so the quotation can reflect a workable production lot.'),('Can you work from existing packaging?','Yes. A current sample, drawing or specification is a useful starting point. Changes need fit, performance and artwork approval before production.'),('Where does the packaging ship?','To your agreed receiving location, co-packer or logistics partner. Receiving appointments, unloading and storage capacity are part of the delivery plan.'),('What technical information should we provide?','Share the contents, filling and storage conditions, line requirements and intended use. Required supplier documentation, application trials and approval responsibilities are agreed for the specific pack.'),('Can I request several components?','Yes. Add formats to your request and include quantities for each. We can discuss how containers, closures, labels, cartons and protective components fit the same program.'),('How are machinery projects handled?','Equipment needs its own scope, operating requirements, acceptance tests and service plan. Include your product, production process and target output in an equipment enquiry.')]
    body+=''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in faqs)+'</div></div></section>'+cta()
    layout('/how-we-work/','Custom Packaging Design, Samples and Production','From packaging brief and sample review to agreed specifications, direct delivery and repeat production.',body,'process')

    body=crumbs([('About',None)])+page_intro('About Ludver','One company.<br>Connected across borders.','We manufacture custom packaging and coordinate the components that go with it. Our teams in San Francisco, Surrey and Linyi work with you from first sample to repeat order.')
    body+='<section class="section rule"><div class="wrap two-column"><div><p class="eyebrow">Packaging, considered together</p><h2>Your product.<br>Your process.<br>Your next run.</h2></div><div class="body-copy"><p>We coordinate glass, plastic and tin containers, closures, flexible packaging, labels, cartons and protective supplies around the requirements of your business.</p><p>Start with one component or a connected packaging program. We work through the fit, material options and commercial details with you, then agree the production and direct-delivery plan.</p><p>Our catalogue shows example formats to start that conversation. The final packaging specification is built around your product and application.</p></div></div></section>'
    body+=('<section class="section muted-section" id="offices"><div class="wrap">'
           '<p class="eyebrow">Our offices</p><div class="office-grid">'
           + ''.join(office_card(office) for office in OFFICES) + '</div></div></section>' + cta())
    layout('/about/','About Our Global Packaging Team','One global packaging company with offices in San Francisco, Surrey and Linyi, Shandong.',body,'about')

    family_options=''.join(f'<option>{e(c["title"])}</option>' for c in CATEGORIES)
    body=crumbs([('Request a quote',None)])+(ROOT/'site-source/quote.html').read_text().replace('__FAMILIES__',family_options)
    layout('/quote/','Request a Custom Packaging Quote','Prepare a Ludver packaging brief with selected formats, quantities, customization and delivery requirements.',body,'quote')
    body=page_intro('Page not found','Let’s find<br>your packaging.','This page may have moved. Browse the catalogue or tell us what you need.','<a class="btn" href="/packaging/">Explore packaging '+arrow()+'</a>')
    layout('/404.html','Page not found','Find Ludver packaging formats and project enquiries.',body,noindex=True)
    (ROOT/'assets/catalogue-data.js').write_text('window.LUDVER_CATALOGUE = '+json.dumps(DATA,ensure_ascii=False,separators=(',',':'))+';\n')
    build_resources(layout, crumbs, page_intro, product_card, PRODUCTS)
    build_legal_pages(layout, crumbs, ENQUIRY_ADDRESS)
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
