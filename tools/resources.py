"""Static resources, portfolio and format recommendations."""
from html import escape as e
from pathlib import Path
from tin_guide import MINIMUMS as TIN_MINIMUMS
from urllib.parse import urlencode
from articles import ARTICLES
import json

# Asset key, brand, format, intrinsic image dimensions and alt text, in display order.
LUDVER_PROJECTS = [
    ('artika', 'Artika', 'Printed Retail Box', (1200, 900),
     'Black retail box for an Artika Sonolok four-pack of acoustic wall panels.'),
    ('fedon', 'Fedon', 'Pancake Flow Wrap', (560, 420),
     'Green wrapper with crimped ends around a hazelnut cream pancake.'),
    ('orika-pouch', 'Orika', 'Resealable Stand-Up Pouch', (1440, 1080),
     'Red Orika Meat Masala pouch with a white slider closure across the top.'),
    ('orika-jars', 'Orika', 'Seasoning Jars', (1600, 1200),
     'Three Mexican seasoning jars with lime-green caps and illustrated labels.'),
    ('the-better-flour', 'The Better Flour', 'Resealable Zipper Pouch', (1344, 1008),
     'Lime-green 1 kg Lean Green Blend flour pouch with a resealable zipper and two tear notches.'),
    ('tiramisu', 'Tiramisu Factory', 'Dessert Label', (1600, 1200),
     'A chocolate brown dessert label showing a jar of tiramisu surrounded by biscuit crumbs.'),
    ('rune-hair-oil', 'Rune', 'Hair Oil Bottle & Cardboard Box', (1440, 1080),
     'Frosted Rune hair oil bottle with a cream cap beside its matching cardboard box.'),
    ('rune-scalp-serum', 'Rune', 'Scalp Serum Dropper Bottle & Cardboard Box', (1440, 1080),
     'Cream Rune scalp serum dropper bottle and matching cardboard box with white lettering.'),
]

MINIMUMS = [
    ('Corrugated mailer boxes',2500,28,'Inside print, board grade and special cuts'),
    ('Folding cartons',2500,28,'Board stock, foil and multiple finishes'),
    ('Rigid boxes',2500,28,'Fitted inserts, wrapped edges and magnets'),
    ('Stand-up pouches',5000,30,'Film structure, shaped edges, valves and spouts'),
    ('Standard plastic bottles with print',5000,30,'Ink colours, print coverage and foil'),
    ('Custom-colour plastic bottles',5000,30,'Quoted individually for resin and colour match'),
    ('Custom-moulded plastic bottles',5000,30,'Quoted individually for your tool and shape'),
    ('Tissue, stickers or inserts',2500,30,'Paper choice and die shape for each item')
]
QUESTIONS = [
    ('Where does Ludver manufacture packaging?', 'We manufacture in China, Vietnam, Malaysia, India, Canada and the USA. Different products come from different locations. Tell us if you have an origin preference and we’ll confirm the proposed location for each component in your quote.'),
    ('Can you design a pack from a sample?', 'Yes. Start with a photo or drawing, the dimensions that matter and one thing you want to improve. We can work through the shape, material, closure and artwork with you. Attach files to the email after you prepare your request.'),
    ('How many units should I order?', 'Start with expected use per design and your next reorder date. The material, tooling and print method all affect the smallest practical run. Use our <a href="/minimums-by-product/">minimums by product</a> to plan a first conversation.'),
    ('Can I use a standard tin with custom printing?', 'Use the <a href="/packaging/tin-containers/#tin-sizes">tin size finder</a> to choose a starting size. We’ll check the tool, confirm lid clearance and review your artwork. See the <a href="/packaging/tin-containers/#tin-faq">tin FAQ</a> for samples, inserts and metal proofs.'),
    ('What is the minimum order for printed tins?', TIN_MINIMUMS),
    ('Can I order a container, label and carton together?', 'Yes. Add each format to one request and tell us who fills and packs the product. We can check the closure fit, label panel, assembled size and delivery schedule together.'),
    ('What happens before production?', 'We agree the drawings, artwork, samples, quality checks and approval responsibilities with you. If your co-packer needs a line trial or supporting documents, share those requirements before we price the job.'),
    ('Can I compare samples before ordering?', 'Ask for a plain fit sample, a decorated sample or a production trial, depending on what you need to check. We’ll confirm availability, charges, freight and timing for the sample you choose.'),
    ('How soon can packaging arrive?', 'Share the date it must reach your dock. We’ll plan back through delivery, transit, production, approvals and sampling. A new tool or an extra proof can extend that schedule.'),
    ('Do you ship directly to my co-packer?', 'Yes. Include the receiving address, appointment hours, pallet limits and any case marking instructions. For multiple destinations, list the quantities and dates for each one.'),
    ('Can you quote a format I don’t see?', 'Yes. Include a reference, target quantity and delivery location in a <a href="/quote/">custom request</a>. We’ll review what’s possible, including alternatives that can use an existing tool.'),
]
PAIRS = {
    'S':'L05 P04 S04','S04':'C02 G01 L03','S03':'P04 L05 S01',
    'L01':'L06 L07 G01','L06':'L09 L10 P04','L07':'L06 G01 F05','L08':'L04 B04 R05','L09':'L02 L06 P04','L10':'L06 L07 T01','L11':'P03 C03 S02',
    'F04':'F15 F16 F17','F10':'F01 F06 F14','F11':'F03 F17 B04','F12':'F08 F03 F04','F13':'L01 L04 B04',
    'F14':'F17 F04 F16','F15':'F09 F04 F14','F16':'F04 F09 F08','F17':'F14 F01 F04',

    'G':'C02 L01 R03','P':'C01 L01 B04','T':'L03 F03 B04',
    'C':'P04 G01 L01','F':'L01 B04 F02','B':'L03 R04 W02',
    'L':'P04 G01 B01','R':'B02 R01 W02','W':'B04 W01 W04',
    'G07':'L01 R03 B04','T07':'L03 B01 B04',
    'G04':'C01 L01 B01','G05':'C06 L01 B01','G06':'L01 B01 R03',
    'P01':'C01 C04 L01','T02':'T05 L03 B04','C04':'P01 C01 G01',
    'P03':'C03 L02 B04','C02':'G01 G02 L01','C03':'P03 L02 B04',
    'R01':'R07 R04 B02','R04':'R08 R01 B03',
    'R03':'G01 G03 B04','R05':'L04 R02 B02','R02':'R01 R05 L04',
    'B04':'R03 W01 W02','B01':'G06 L03 B04','B02':'R04 R01 L03',
    'F02':'F05 L01 B04','F01':'F06 L01 B04','L02':'P03 C03 B04',
    'G08':'C02 L05 R03','G09':'C02 L05 R03','G10':'L01 R03 B04',
    'P05':'C07 L01 B04','P06':'C06 L01 B04','P07':'L02 B05 B04',
    'T01':'T08 F03 L03','T08':'F03 B05 B04',
    'C05':'G07 C04 L01','C06':'P06 G05 C04','C07':'P05 P04 C04',
    'F05':'F07 L01 B04','F07':'F05 L01 B04','F08':'F04 B06 B04','F09':'F04 B01 B04',
    'B05':'P07 T02 B01','B06':'G06 P04 L03','L05':'G08 G09 P04',
    'R07':'R08 B02 R01','R08':'R07 R01 L03',
    'L04':'B04 W01 R05','W01':'B04 W03 W04','W04':'B04 W01 W03'
}

def related_formats(category, product, products):
    ref = product['id'][3:]
    wanted = PAIRS.get(ref, PAIRS[ref[0]]).split()
    by_id = {p['id'][3:]:(c,p) for c,p in products}
    assert ref not in wanted and len(set(wanted)) == 3
    return [by_id[key] for key in wanted]

def link(path, label):
    return f'<a class="project-link" href="{path}">{e(label)} <span aria-hidden="true">↗</span></a>'

def request(title, copy, topic=''):
    href='/quote/' + ('?'+e(urlencode({'format':topic})) if topic else '')
    return f'<div class="wrap cta-strip"><div><h2>{e(title)}</h2><p>{e(copy)}</p></div><a class="btn" href="{href}">Request a factory-direct quote</a></div>'

def advice(title, text):
    return f'<div class="advice"><h2>{e(title)}</h2><p>{e(text)}</p></div>'

def gallery_card(entry):
    slides = []
    for filename, description in entry['slides']:
        src = '/assets/portfolio/' + e(filename)
        if filename.endswith(('.mp4', '.webm')):
            slides.append(f'<video class="work-photo" controls playsinline preload="metadata" src="{src}" aria-label="{e(description)}"></video>')
        else:
            slides.append(f'<img class="work-photo" src="{src}" loading="lazy" width="1600" height="1200" alt="{e(description)}">')
    brand = e(entry['brand'])
    return f"""<figure id="{e(entry['id'])}">
      <div class="work-gallery" role="group" aria-roledescription="carousel" aria-label="{brand}">
        <div class="work-track" tabindex="0">{''.join(slides)}</div>
        <div class="work-controls" hidden>
          <button type="button" aria-label="Previous view">‹</button>
          <output>1 / {len(slides)}</output>
          <button type="button" aria-label="Next view">›</button>
        </div>
      </div>
      <figcaption><strong>{brand}</strong><span>{e(entry['format'])}</span></figcaption>
    </figure>"""


def render_portfolio():
    groups = json.loads(Path(__file__).with_name('portfolio.json').read_text())
    originals = {row[0]: row for row in LUDVER_PROJECTS}
    links, sections = [], []
    for category, entries in groups.items():
        anchor = category.lower().replace(' & ', '-').replace(' ', '-')
        links.append(f'<a href="#{anchor}">{e(category)}</a>')
        cards = []
        for entry in entries:
            if isinstance(entry, dict):
                cards.append(gallery_card(entry))
                continue
            if isinstance(entry, str):
                key, brand, product, (width, height), description = originals[entry]
            else:
                key, brand, product = entry
                width, height = 1600, 1200
                description = f'{brand} {product}'
            loading = 'lazy' if sections or len(cards) >= 3 else 'eager'
            cards.append(f"""<figure id="{e(key)}">
              <img class="work-photo" src="/assets/portfolio/{e(key)}.webp?v=studio1" width="{width}" height="{height}"
                   loading="{loading}" alt="{e(description)}">
              <figcaption><strong>{e(brand)}</strong><span>{e(product)}</span></figcaption>
            </figure>""")
        sections.append(f"""<section class="work-group" id="{anchor}">
            <h2>{e(category)}</h2><a href="#projects">All categories ↑</a>
            <div class="portfolio-grid">{''.join(cards)}</div></section>""")
    return f"""
    <section class="wrap work" id="projects" aria-labelledby="project-title">
        <div class="portfolio-head">
            <h1 id="project-title">Ludver Projects</h1>
            <a class="btn" href="/quote/?mode=match">Match my packaging</a>
        </div>
        <nav class="work-index" aria-label="Packaging categories">{''.join(links)}</nav>
        {''.join(sections)}
        <script src="/assets/portfolio.js?v=1" defer></script>
    </section>"""

def minimums():
    rows=''.join(f'<tr><th scope="row">{name}</th><td>{n:,}</td><td>~{days} days</td><td>{drivers}</td></tr>' for name,n,days,drivers in MINIMUMS)
    families = ['Cartons and boxes']*3 + ['Pouches & Bags'] + ['Plastic containers']*3 + ['Several components / not sure yet']
    options=''.join(f'<option data-units="{n}" data-family="{family}">{name}</option>' for (name,n,_,_),family in zip(MINIMUMS,families))
    return f'''<div class="wrap rule guide-area">
    <p class="guide-note">Use these industry benchmarks for early budgeting. Ludver confirms your minimum and schedule in a project quote.</p>
    <table class="minimums"><caption class="visually-hidden">Planning figures per artwork after sample approval</caption>
    <thead><tr><th scope="col">Product</th><th scope="col">Per design</th><th scope="col">Production</th><th scope="col">What can change the run</th></tr></thead><tbody>{rows}</tbody></table>
    <p class="source-note">Figures from <a href="https://www.pakingduck.com/low-moq-custom-packaging">Paking Duck’s published minimums</a>. Allow roughly 10 days for samples as a planning reference. Production starts after sample approval. Add time for tooling, revisions and delivery as needed.</p>
    <div class="reading"><h2>Printed tins</h2><p>{TIN_MINIMUMS} <a href="/packaging/tin-containers/#tin-sizes">Compare tin sizes</a></p></div>
    <form class="planner" data-planner hidden>
    <div><p class="eyebrow">Order planner</p><h2>How many designs?</h2><p>Assume each design runs separately at the starting quantity. If your quantities vary by design, include the split in your request.</p></div>
    <div><label>Product<select name="format" id="plan-format">{options}</select></label>
    <label>Number of designs<input id="designs" required type="number" name="designs" inputmode="numeric" value="2" min="1" max="999" step="1"></label>
    <output for="plan-format designs" aria-live="polite"></output>{link('/quote/','Use this estimate in my quote')}</div></form>
    <div class="reading"><h2>What sets the minimum?</h2>
    <p>Each run needs time for colour, machine setup and checks. A cutting die can serve a family of cartons in the same size. A special paper or resin may have its own order size, even when you need only a few finished packs.</p>
    <h2>Start with the part buyers notice.</h2><p>For a small launch, try a standard bottle with a distinctive label or one plain box with a different sleeve for each scent. If you need a few hundred pieces to test a design, compare short-run digital printing before investing in tooling.</p>
    <h2>Bring your actual mix.</h2><p>Three flavours at 5,000 printed pouches each means 15,000 bags if every design runs separately. If one flavour sells slowly, ask which variants can share film or print setup. For glass, tins, closures and other formats, bring the dimensions, finish and quantity so we can check the right production route.</p>
    {link('/articles/custom-packaging-minimum-order-quantities/','See how to handle uneven quantities')}</div></div>''' + request('Have a smaller run in mind?', 'Tell us what you need per design, what can change and when your first order needs to arrive.')

COMPARISON = [
('Launch date','Allow for samples, approval, production and international transport if shipping overseas. Build the plan around the arrival date.','For a US receiving location, ask what an available domestic production slot would save on transit or a second proof.'),
('Shape and finish','For a decorated container and matching box, check which steps can happen together and which need another plant.','Ask which existing shapes, dies and local finishing options can deliver the same result with fewer transfers.'),
('Order size','Compare a consolidated repeat run with the space and cash needed to receive it. Check the minimum by colour and design.','Price smaller, more frequent releases if artwork changes often. Check which minimum applies to each release.'),
('Delivered cost','Include tooling, packing density, freight, clearance, applicable duties and final delivery. Confirm what the quote already includes.','Include setup, any outsourced finishing, domestic freight and receiving charges. Ask how long repeat pricing is valid.'),
('Approvals','Agree on a signed sample, colour reference and inspection record. Set a review time that works across time zones.','Use the same acceptance criteria. If an on-site review matters, ask whether you can attend a trial or first run.'),
('Reorders','Plan backwards from the date stock runs out. Identify who can approve a change while the run is still on the line.','Ask how quickly the next production slot can be secured. Proximity helps with shipping but doesn’t reserve capacity.')
]

def comparison():
    rows=''.join(f'<div class="compare-row"><h3>{question}</h3><p><strong>China</strong>{cn}</p><p><strong>USA</strong>{us}</p></div>' for question,cn,us in COMPARISON)
    return f'''<div class="wrap guide-area rule"><div class="compare-heading" aria-hidden="true"><span>Decision</span><span>China</span><span>USA</span></div>{rows}
    <div class="reading"><h2>Which route fits your next order?</h2>
    <p><b>A first retail test in California.</b> Your formula is ready, but the artwork may change after launch. Price a standard bottle and locally printed labels against a fully decorated import. If the first run sells slowly, compare the cost of changing only the labels with replacing the whole pack.</p>
    <p><b>A repeat gift set with a fixed design.</b> Your tin, insert and carton have a predictable annual volume. Ask for a coordinated run in China as well as a US quote. Compare the price of a complete set at your dock and the cost of replacing a damaged component in time for launch.</p>
    {advice('You can split the work.', 'A common container made in one country can carry a changing label printed closer to your filler. Check the label panel against an approved container and agree who owns the fit before placing either order.')}
    <h2>Give both teams the same brief.</h2><p>Send one drawing revision, quantities by design, required approvals, destination and latest arrival date. Ask for tooling ownership, a sample schedule and the remedy if the delivery differs from the approved pack. Compare the first run and the repeat separately.</p>
    {link('/articles/compare-delivered-packaging-costs/', 'Work through a delivered-cost example')}</div></div>''' + request('Compare two production routes.', 'Share your specification and delivery location. We’ll check the options available for your product.', 'Compare China and USA production options')

def article_card(article):
    slug,image,date,topic,title,summary,alt=article[:7]
    return f'''<a class="story-card" href="/articles/{slug}/"><img src="/assets/articles/{image}-small.webp" width="600" height="400" loading="lazy" alt="{e(alt)}"><div class="story-kicker">{e(topic)} · {date}</div><h2>{e(title)}</h2><p>{e(summary)}</p><span class="project-link">Read article ↗</span></a>'''

def build_resources(layout, crumbs, intro, product_card, products):
    by_id={p['id'][3:]:(c,p) for c,p in products}
    for slug,title,heading,desc,body in [
        ('portfolio','Portfolio','Portfolio','Explore Ludver packaging projects, from printed labels and flow wraps to resealable pouches, seasoning jars and retail boxes.', render_portfolio()),
        ('faq','FAQ','Frequently asked questions','Planning a first order or switching a component? Here’s how to start, what to share and what we’ll confirm with you.',
         '<div class="wrap questions">'+''.join(f'<details{" open" if i==0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i,(q,a) in enumerate(QUESTIONS))+'</div>'+request('Still have a question?', 'Tell us what you’re packing and where you’re getting stuck.')),
        ('minimums-by-product','Minimums by Product','Minimums by product','Plan your first order by design. Compare starting quantities, estimate a full run and see where a simpler specification could bring the minimum down.',minimums()),
        ('china-vs-usa-manufacturing','China vs USA manufacturing','China vs USA manufacturing','Which route gets the right pack to your filling line on time? Compare the same design, order size and destination across both locations.',comparison()),
        ('articles','Articles','Packaging articles','Practical guides to choosing components, planning production and comparing quotes. Each guide includes a worked example or a check you can try with a sample.',
         '<div class="wrap rule journal"><p class="eyebrow">2026 collection · Editorial dates</p><div class="story-grid">'+''.join(article_card(a) for a in reversed(ARTICLES))+'</div></div>'+request('Have a project in mind?', 'Bring a sample, a target quantity or a question from one of our guides.'))
    ]:
        first=crumbs([(title,None)])
        if slug != 'portfolio':
            first+=intro('Ludver resources',heading,desc)
        search_title = {'portfolio':'Custom Packaging Portfolio', 'faq':'Custom Packaging FAQ',
                        'articles':'Packaging Guides for Buyers', 'minimums-by-product':'Packaging Minimum Order Quantities',
                        'china-vs-usa-manufacturing':'Packaging Manufacturing in China vs the USA'}[slug]
        layout('/'+slug+'/',search_title,desc,first+body,slug)

    for i,(slug,image,date,topic,title,summary,alt,ids,question,sections,example) in enumerate(ARTICLES):
        next_article=ARTICLES[(i+1)%len(ARTICLES)]
        extra={'order-minimums':('/minimums-by-product/','Try the order planner'),
               'delivered-cost':('/china-vs-usa-manufacturing/','Compare China and USA manufacturing')}.get(image)
        body=crumbs([('Articles','/articles/'),(title,None)])
        body+=f'''<article class="wrap feature"><header><p class="eyebrow">{e(topic)} · Editorial date {date}</p><h1>{e(title)}</h1><p class="page-lede">{e(summary)}</p></header>
        <figure><img src="/assets/articles/{image}.webp" width="1296" height="864" fetchpriority="high" alt="{e(alt)}"><figcaption>Illustrative packaging concept</figcaption></figure>
        <div class="reading">''' + ''.join(f'<h2>{e(h)}</h2><p>{e(t)}</p>' for h,t in sections)
        body+=advice(*example)+(link(*extra) if extra else '')
        if image == 'food-production':
            body+='<h2>Prepare a brief for your co-packer</h2><p>Use the fillable worksheet to record line limits, assign each component and plan the trial. Save a copy on your device before sharing it with your filler.</p>'
            brief = 'assets/ludver-co-packer-packaging-brief.pdf'
            size_kb = round((Path(__file__).resolve().parents[1] / brief).stat().st_size / 1024)
            body+=link('/' + brief, f'Download the packaging brief (fillable PDF, {size_kb} KB)')
            body+='<p>Compare <a href="/industries/food-beverage/">food packaging formats for your filling line</a>.</p>'
        body+='</div></article>'
        cards=''.join(product_card(*by_id[key]) for key in ids.split())
        body+='<div class="wrap article-formats rule"><p class="eyebrow">From the catalogue</p><h2>Explore related formats.</h2><div class="product-grid related-grid">'+cards+'</div></div>'
        body+=request(question,'Include the details you have. We’ll work through the rest with you.',title)
        body+='<div class="wrap read-next rule"><p class="eyebrow">Read next</p>'+link('/articles/'+next_article[0]+'/',next_article[4])+'</div>'
        layout('/articles/'+slug+'/',title,summary,body,'articles')
