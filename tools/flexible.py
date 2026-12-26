"""Shared buying guidance and HTML for the flexible division."""
from html import escape as esc
from urllib.parse import quote

HUB = '/packaging/flexible-packaging-labels/'
TITLE = 'Flexible Packaging & Labels'
IDS = ('labels','sleeves-bands','pouches-rollstock','films-rollstock')
FEATURES = {'Print':'Custom printing','Matte':'Matte finish','Gloss':'Gloss finish','White':'White ink','Metallic':'Metallic finish','Variable':'Variable print','Cold':'Cold application','Security':'Tamper evidence','Barrier':'Barrier options'}
MATERIALS = ['Paper','BOPP','PET','PE','PP','CPP','Aluminum foil','Paper laminate','PETG','PA']
# The dimensions are worked examples, never limits on manufacturing.
GUIDES = {
'labels':('How to size a label', 'Finished width × height', 'Measure the label itself, without the backing. A 5½ × 3 inch label measures 139.7 × 76.2 mm.',
 [('Fit the panel','Wrap paper around the straight wall of the container. Mark the edges, leaving a gap or overlap as needed. For a round label, send the diameter. For a taper, send a sample or drawing.'),
 ('Choose the face and adhesive','Start with coated paper for a dry shelf or BOPP film for moisture. Tell us if the label must peel off, stay put on a cold pack or grip a textured surface. In-mold labels go into the mold during production.'),
 ('Match the roll','For roll labels, send the core’s inside diameter, maximum roll diameter, label gap and quantity per roll. A 3 inch core is 76.2 mm. Show whether labels face in or out and which edge comes off first.'),
 ('Plan the print run','Give a quantity for each design, any spot colours, matte or gloss finish and barcode location. On clear or silver film, identify areas that need solid white ink.')]),
'sleeves-bands':('How to size a sleeve','Layflat width × cut length','Measure an unused tube from fold to fold, then along its length. The flat width differs from the bottle diameter.',
 [('Choose the coverage','Use a full sleeve for a contoured body, a partial sleeve for one panel or a breakable band across the cap. For a simple adhesive seal, compare a tamper-evident label.'),
 ('Measure the container','Measure around the widest point the sleeve passes over, including the closure if it is already on. Also measure around the narrowest part to be covered. Mark the two edges on a photo.'),
 ('Confirm the line','Share your heat tunnel type, speed and container material for shrink film. For a stretch sleeve, check how far the film must open and whether it grips after release.'),
 ('Proof the artwork','Keep small type away from the seam and tear path. Test a printed grid on the actual container before approving distortion corrections and barcode placement.')]),
'pouches-rollstock':('How to size a pouch','Width × height × open depth','Measure the empty pack edge to edge. For a bottom gusset, count both folds. Two 40 mm folds give 80 mm of open depth.',
 [('Choose how to fill','For bags delivered ready to fill, confirm which edge opens. If your line starts with a roll and makes the pack itself, choose Films & Rollstock.'),
 ('Check the usable space','Include seams in outside dimensions. Also record the space inside the seals, below a zipper or next to the spout. Send a drawing for side folds, handles and wicket holes.'),
 ('Test with your product','Share fill weight and bulk density. A powder and a snack can occupy very different volumes at the same weight. Fill a sample and check headspace, stability and seal clearance.'),
 ('Choose the layers','Identify the shelf life, storage temperature and sensitivity to air, moisture and light. Choose a zipper, valve or spout with the filling and sealing equipment in mind.')]),
'films-rollstock':('How to size a web','Web width × print repeat','Measure across the roll, then along the feed between identical points on consecutive designs. Plain film needs no print repeat.',
 [('Start with the machine','Send the model, forming set, number of lanes and horizontal or vertical feed. A marked strip from a successful run helps establish seal, cut and sensor positions.'),
 ('Check the roll limits','Confirm core inside diameter, maximum outside diameter, weight and unwind direction. Mark the print side, sealant side and registration mark position.'),
 ('Choose the film structure','PET or BOPP can carry print. PE or CPP can form the inner seal. A foil layer can block light. Give total thickness in microns and identify every layer of an existing laminate if known.'),
 ('Set measurable targets','For oxygen or moisture protection, send oxygen transmission (OTR) or water vapour transmission (WVTR) targets with test temperature and humidity. Validate the finished seals at production speed.')])
}
def diagram(c):
    key=c['id']
    _,caption,description,_=GUIDES[key]
    drawing={
    'labels':'''<rect x="39" y="35" width="180" height="98" rx="7" fill="#fffdf8"/><path d="M48 35v98m162-98v98" stroke-dasharray="3 4" opacity=".45"/><g fill="#185242" stroke="none"><circle cx="129" cy="67" r="13"/><path d="M92 93q16-20 36-6t39-7v13q-18 21-39 7t-36 8Z"/><rect x="112" y="114" width="34" height="2"/></g>''',
    'sleeves-bands':'''<path fill="#c8d9c1" d="M39 35h180v98H39z"/><path d="M52 35v98M206 35v98M188 35v98" stroke-dasharray="4 4"/><ellipse cx="129" cy="35" rx="90" ry="9" fill="#fdf9ee"/><path d="M39 133q90-15 180 0" fill="none"/><path d="M88 92h80m-70 8h60"/><circle cx="128" cy="68" r="12" fill="#bc8647" stroke="none"/>''',
    'pouches-rollstock':'''<path d="M39 35h180v98H39z" fill="#b9d0ba"/><path d="M39 48h180M39 52h180M39 132q90-45 180 0M50 52v75M208 52v75" fill="none"/><path d="M40 132q90-18 178 0" stroke-dasharray="4 4" fill="none"/><circle cx="129" cy="79" r="13" fill="#fff9ec"/><path d="M102 101h54"/>''',
    'films-rollstock':'''<path d="M39 35h180v116H39z" fill="#e0dcc7"/><rect x="57" y="41" width="143" height="84" fill="#fffcf1"/><path d="M39 133h180M39 35h180" stroke-dasharray="3 4"/><path d="M209 35v9m0 89v9" stroke-width="7"/><circle cx="129" cy="73" r="15" fill="#bcd1bb"/><path d="M100 102h58M113 110h32"/>'''
    }[key]
    a,b={'labels':('Width','Height'),'sleeves-bands':('Layflat','Cut length'),'pouches-rollstock':('Width','Height'),'films-rollstock':('Web width','Repeat')}[key]
    return f'''<a href="#measure" class="measure-art"><svg aria-hidden="true" viewBox="0 0 265 156" stroke="#245540" stroke-width="1.4" fill="none">{drawing}<path d="M39 26v-9m0 4h180m0-4v9M228 35h9m-5 0v98m-4 0h9" stroke="#895c2a"/><g font-size="13" fill="#62401b" stroke="none" text-anchor="middle"><text x="129" y="14">{a}</text><text transform="translate(248 84) rotate(-90)">{b}</text></g></svg><div><strong>{caption}</strong><p>{description}</p><span>Measuring guide ↓</span></div></a>'''
def tabs(families,active):
    links=''.join(f'<a href="/packaging/{c["id"]}/"'+(' aria-current="page"' if c==active else '')+f'>{esc(c["title"])}</a>' for c in families)
    return '<nav class="flex-tabs" aria-label="Flexible packaging and labels">'+links+'</nav>'
def filters(products,include_category=''):
    mats={m for p in products for m in p.get('materials',[])}
    attrs={a for p in products for a in p.get('features',[])}
    options=''.join(f'<option>{m}</option>' for m in MATERIALS if m in mats)
    choices=''.join(f'<option value="{k}">{v}</option>' for k,v in FEATURES.items() if k in attrs)
    category=f'<label>Packaging family<select name="category"><option value="">All families</option>{include_category}</select></label>' if include_category else ''
    extras = '' if category else f'''<label>Material<select name="material"><option value="">All materials</option>{options}</select></label><label>Product attribute<select name="feature"><option value="">All attributes</option>{choices}</select></label>'''
    return f'''<form hidden class="catalogue-filters flex-filters" role="search" aria-label="Filter formats"><label>Search formats<input name="search" type="search" placeholder="{'Try jars, pouches or labels' if category else 'Search by name or use'}" autocomplete="off"></label>{category}{extras}<button class="filter-reset" type="reset">Clear filters</button></form>'''
def material_help(cats):
    definitions = {
        'Paper':'Coated or textured stock for dry applications. Check the coating with your ink and adhesive.',
        'BOPP':'Biaxially oriented polypropylene. A film for clear, white or metallic labels and printed wraps.',
        'PET':'Polyethylene terephthalate. A polyester film used for strength and print stability.',
        'PE':'Polyethylene. Flexible film often used for heat-seal layers and stretch sleeves.',
        'PP':'Polypropylene. A film family that includes BOPP and CPP. Match the grade to the process.',
        'CPP':'Cast polypropylene. Often used as an inner seal layer.',
        'Aluminum foil':'An opaque layer for products sensitive to light, moisture or oxygen. Check the seals and flex resistance.',
        'Paper laminate':'Paper combined with a film or foil layer for extra protection or sealability.',
        'PETG':'Glycol-modified polyester. For shrink sleeves, match shrink behaviour to the container and tunnel.',
        'PA':'Polyamide, also called nylon. A layer to consider for vacuum bags that need puncture resistance.'
    }
    relevant={m for c in cats for p in c['products'] for m in p['materials']}
    items=''.join(f'<div><dt>{name}</dt><dd>{definition}</dd></div>' for name,definition in definitions.items() if name in relevant)
    return f'<details class="material-help"><summary>Compare materials</summary><dl>{items}</dl><p>Materials and finishes are options to review. We confirm the combination for your product before quoting.</p></details>'

def directory(cats,card,options=''):
    items=[(c,p) for c in cats for p in c['products']]
    form=filters([p for c,p in items],options)
    examples='<div class="search-examples" hidden>Try <a href="?search=coffee+bag">coffee bags</a><a href="?search=spice+jar">spice jars</a><a href="?search=shrink+sleeve">shrink sleeves</a><a href="?search=thermal+labels">thermal labels</a></div>' if options else ''
    terms = '' if options else material_help(cats)
    return f'''{form}{examples}<div class="flex-count"><p class="result-count" aria-live="polite">{len(items)} example formats</p>{terms}</div><div class="product-grid">{''.join(card(c,p) for c,p in items)}</div><p class="empty-results" hidden>No matches here. Clear your filters or <a data-custom-search href="/quote/">ask about a custom format ↗</a>.</p>'''
def landing(families,card):
    choices=''.join(f'''<a href="/packaging/{c['id']}/"><img src="/assets/catalogue/{c['products'][0]['slug']}.webp" width="100" height="100" alt=""><div><strong>{esc(c['title'])} ↗</strong><span>{len(c['products'])} formats</span></div></a>''' for c in families)
    return f'''<div class="wrap flex-landing"><h1>Flexible Packaging &amp; Labels</h1><p class="page-lede">Decorating a container? Start with labels or sleeves. For ready-to-fill packs, choose pouches and bags. If your machine forms the pack, look at rollstock.</p><nav class="flex-choices" aria-label="Browse by type">{choices}</nav>{directory(families,card)}</div>'''
def family(c,families,card,photo):
    title=esc(c['title'])
    heading,_,_,guide=GUIDES[c['id']]
    shortcut = '<a class="btn" href="/packaging/labels/studio/">Label Studio</a><a class="project-link" href="/formats/product-roll-labels/#calculator">Calculate wrap size ↗</a>' if c['id']=='labels' else ''
    rows=''.join(f'<li><h3>{k}</h3><p>{v}</p></li>' for k,v in guide)
    match='/quote/?mode=match&amp;family='+quote(c['title'])
    return f'''<div class="wrap flex-family">{tabs(families,c)}
    <div class="category-hero flex-hero"><div><h1>{title}</h1><p class="page-lede">{esc(c['description'])}</p><div class="guide-links"{' style="align-items:center"' if shortcut else ''}>{shortcut}<a class="project-link" href="{match}">Match my packaging ↗</a></div></div>{diagram(c)}</div>
    <section aria-label="Available formats">{directory([c],card)}</section></div>
    <section id="measure" class="section muted-section"><div class="wrap flex-guide"><div><p class="eyebrow">Measuring guide</p><h2>{heading}</h2><div class="category-hero-image">{photo(c)}</div></div><div><ol>{rows}</ol><a class="project-link" href="{match}">Start from a photo or sample ↗</a></div></div></section>'''
def wrap_calculator(p):
    if p['id'] not in ('LD-L01','LD-L05','LD-L06','LD-L07','LD-L09','LD-L10'):
        return ''
    return '''<details id="calculator" class="wrap-calc" hidden><summary>Calculate a wrap label for a round jar or bottle</summary>
    <p>For straight cylinders only. Measure across the outside of the body, away from the shoulder. Use the height you want the label to cover.</p>
    <div class="calc-inputs"><label>Body diameter<input name="diameter" type="number" min="0.001" step="any" placeholder="70"></label>
    <label>Label height<input name="height" type="number" min="0.001" step="any" placeholder="50"></label>
    <label>End gap<input name="gap" type="number" min="0" step="any" placeholder="3"></label>
    <label>Units<select name="units"><option>mm</option><option>in</option></select></label></div>
    <p>Width is the circumference minus the gap between ends. Use zero for touching edges. Check the fit with a paper proof.</p>
    <output aria-live="polite"></output><button type="button" class="project-link" disabled>Use this size</button></details>'''

def roll_guide(p):
    if not p['id'].startswith('LD-L') or p['id']=='LD-L11':
        return ''
    return '''<details class="roll-guide"><summary>What should I specify for a roll?</summary>
    <p><b>Fit.</b> Give the core inside diameter and the largest outside diameter your machine takes. A 3 in core is 76.2 mm. Also include liner width, gap between labels and labels per roll.</p>
    <p><b>Direction.</b> State whether labels face out or in and which edge comes off first (top, bottom, left or right). A picture of the roll on your machine works too.</p>
    <p><b>Example request.</b> 5,000 per design, 2 designs. 1,000 labels per roll, 3 in core, 8 in maximum outside diameter, wound out, left edge first. Confirm the roll count fits the diameter.</p>
    </details>'''

def planner(p):
    if 'example' not in p:return ''
    measures=' × '.join(p['measures'])
    mm=' × '.join(map(str,p['example']))
    inches=' × '.join(f'{x/25.4:.3f}'.rstrip('0').rstrip('.') for x in p['example'])
    options=''.join(f'<option>{m}</option>' for m in p['materials'])
    return f'''<section class="spec-plan" data-plan="{p['id']}"><h2>{measures}</h2>
    <p class="example-size">Example only &nbsp; <b>{mm} mm</b> &nbsp; / &nbsp; {inches} in</p>
    <p>{esc(p['measureTip'])}</p>
    <div class="buyer-input" hidden><label>Size, units and notes <input type="text" maxlength="180" placeholder="e.g. {mm} mm" autocomplete="off"></label><label>Material<select><option value="">Help me choose</option>{options}</select></label></div>
    {wrap_calculator(p)}{roll_guide(p)}<p class="plan-status" role="status"></p></section>'''
