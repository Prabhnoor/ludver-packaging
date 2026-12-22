"""Page metadata and editorial links. Format IDs are the stable catalogue keys."""
import json
from html import escape
from offices import OFFICES

ORIGIN = 'https://ludver.com'
LOGO = '/assets/ludver-logo.svg'

def structured(data):
    payload = json.dumps({'@context': 'https://schema.org', **data}, ensure_ascii=False, separators=(',', ':'))
    return '<script type="application/ld+json">' + payload.replace('<', '\\u003c') + '</script>'

def company():
    addresses = [{
        '@type': 'PostalAddress',
        'streetAddress': ', '.join(filter(None, (office.street, office.district))),
        'addressLocality': office.city, 'addressRegion': office.region,
        'postalCode': office.postal_code, 'addressCountry': office.code,
        'email': office.email,
    } for office in OFFICES]
    return structured({'@type': 'Organization', 'name': 'Ludver Packaging',
                       'address': addresses,
                       'legalName': 'Ludver Packaging LLC', 'url': ORIGIN + '/',
                       'logo': ORIGIN + LOGO})

def hierarchy(items):
    return structured({'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': index, 'name': label, **({'item': ORIGIN + path} if path else {})}
        for index, (label, path) in enumerate([('Home', '/'), *items], 1)
    ]})

# Titles and descriptions reflect the choices a buyer can make on each format page.
FORMAT_COPY = {
    'G01': ('Straight-Sided Glass Jars for Spreads', 'Choose a wide opening for thick spreads and a straight panel for wraparound labels. Compare matching lids and divided cases for your glass jars.'),
    'G02': ('Hexagonal Glass Jars for Honey and Preserves', 'Plan a hexagonal glass jar for honey, jam or a gift set. Check the width of each face against your label and compare lid options.'),
    'G03': ('Glass Bottles for Sauces and Dressings', 'Compare narrow-neck glass bottles for sauces and dressings. Check pour rate, fill conditions and cap fit before requesting a quote.'),
    'G04': ('Boston Round Glass Bottles', 'Choose a Boston round glass bottle for a liquid product. Review the neck finish, dispensing options and available space for your label.'),
    'G05': ('Glass Spice Jars and Shaker Tops', 'Pair a glass spice jar with a dispensing top for dried herbs or seasoning blends. Check the opening against the size of your ingredients.'),
    'G06': ('Glass Dropper Bottles for Oils and Serums', 'Match a glass bottle and pipette to your oil or serum. Review fill volume, pipette length and compatibility with the formula.'),
    'G07': ('Mason-Style Glass Jars for Preserves', 'Plan a mason-style glass jar for jam or preserves. Compare capacity, lid fit and the label area between the shoulder and base.'),
    'G08': ('Round Glass Food Jars for Sauces', 'Review a round glass jar for pasta sauce or relish. Plan the fill volume, curved shoulder, label panel and matching closure.'),
    'G09': ('Wide-Mouth Glass Jars for Salsa and Dips', 'Check a low, wide-mouth glass jar against your salsa filling line, spoon access, lid and case count. See the co-packer planning guide.'),
    'G10': ('Glass Oil Bottles with Pourer Inserts', 'Compare slender glass bottles for olive and infused oils. Match the neck finish to a pourer insert and cap, then check the flow with your oil.'),
    'P01': ('Wide-Mouth PET Jars for Powders', 'Choose a PET jar opening that clears your scoop. Compare cap sizes and tooling options across a range of powders or dry ingredients.'),
    'P02': ('Low-Profile PP Jars for Creams and Pastes', 'Explore shallow polypropylene jars for creams and pastes. Check access to the product, lid fit and compatibility with the formula.'),
    'P03': ('Polypropylene Tubs with Matching Lids', 'Plan a polypropylene tub and lid around your filling process. Review the rim, closing method and trial requirements for the packed product.'),
    'P04': ('Round PET Bottles for Liquid Products', 'Compare capacity, neck finish and label space for a round PET bottle. Check existing tooling options before commissioning a new shape.'),
    'P05': ('HDPE Squeeze Bottles for Sauces', 'Choose a squeezable HDPE bottle for ketchup, mustard or other condiments. Test how the sauce flows through the dispensing tip.'),
    'P06': ('Clear PET Spice Shakers for Seasonings', 'Plan a clear PET spice shaker with front and back labels. Compare dispensing tops and check the openings with your seasoning blend.'),
    'P07': ('Tamper-Band Deli Tubs for Prepared Foods', 'Explore deli tubs with a breakaway band for dips and prepared salads. Check lid fit, first opening and the filled pack on your line.'),
    'T01': ('Custom Round Tea Tins', 'Size a round tea tin for loose leaves or a sealed refill pouch. Check the opening, lid clearance and artwork against a filled sample.'),
    'T02': ('Rectangular Gift Tins for Cookies and Candy', 'Plan a rectangular gift tin around the tray for chocolates, cookies or a mixed assortment. Allow space for the lid, inserts and artwork.'),
    'T03': ('Square Tin Canisters for Tea and Dry Blends', 'Size a square tin for tea sachets or dry blends. Use the four flat panels to plan your artwork and check the lid against the filled product.'),
    'T04': ('Custom Oval Tins for Sweets and Gifts', 'Compare low oval tins for wrapped sweets, keepsakes and small gifts. Check the usable space at the curved ends and the fit of the lid.'),
    'T05': ('Custom Tins with Window Lids', 'Plan a round tin with a clear lid panel for cookie assortments or gifts. Review how much of the product shows through the window.'),
    'T07': ('Aluminum Screw-Top Tins for Balms', 'Explore a shallow aluminum tin with a twist-off lid for balms and solid fragrances. Check closure fit and compatibility with your formula.'),
    'T08': ('Double-Lid Tea Caddies for Loose Tea', 'Plan a tea caddy with a fitted inner lid and decorative outer cap. Review fill volume, access and the space needed for both lids.'),
    'C01': ('Plastic Screw Caps for Jars and Bottles', 'Match a continuous-thread plastic screw cap to a jar or bottle. Check the neck finish, liner contact and opening torque on a sample.'),
    'C02': ('Metal Lug Caps for Glass Jars and Bottles', 'Select a twist-off metal lug cap for a compatible glass finish. Bring the jar drawing and filling conditions to your closure review.'),
    'C03': ('Press-On Lids for Plastic Tubs', 'Compare press-on lids for your tub rim and closing equipment. Check the fit and the opening experience with a filled sample.'),
    'C04': ('Cap Liners and Container Seals', 'Review liner materials and seals alongside your container, closure and filling process. Identify the tests needed for the complete pack.'),
    'C05': ('Metal Screw Lids for Threaded Glass Jars', 'Match a metal screw lid to a continuous-thread jar or bottle. Review the neck drawing, sealing surface and opening requirements.'),
    'C06': ('Dual-Flap Shaker Caps for Spices', 'Compare sprinkle and spoon openings on a dual-flap shaker cap. Test both sides with the actual herb or spice blend and a matching jar.'),
    'C07': ('Flip-Top Dispensing Caps for Bottles', 'Plan a hinged dispensing cap for a condiment bottle. Check the opening size, one-handed use and product flow with the matching container.'),
    'F01': ('Custom Printed Stand-Up Pouches', 'Plan a printed stand-up pouch for snacks or dry foods. Compare bottom gussets, films, seals and zipper options, and see the Orika spice pouch.'),
    'F02': ('Printed Flat-Bottom Pouches for Coffee and Tea', 'Compare flat-bottom pouches with a rectangular base and multiple print panels. Check the filled shape, artwork and seal areas before production.'),
    'F03': ('Three-Side-Seal Pouches for Dry Foods', 'Review lay-flat pouches for dry food portions. Match the open edge, seal widths and usable dimensions to your filling operation.'),
    'F04': ('Printed Rollstock for Form-Fill-Seal Lines', 'Specify printed film by web width, repeat length and seal requirements. Compare rollstock and premade pouches for your filling equipment.'),
    'F05': ('Coffee Bags with Degassing Valves', 'Plan a coffee bag for freshly roasted beans. Check one-way valve placement, fill weight and the space needed for sealing and artwork.'),
    'F06': ('Resealable Stand-Up Zipper Pouches', 'Compare press-to-close zipper pouches for dried fruit, nuts and other multi-serve products. Allow enough space above the fill for resealing.'),
    'F07': ('Printed Side-Gusset Coffee Bags', 'Choose a side-gusset bag for whole bean coffee. Check how the folded panels expand and where the seams and artwork sit after filling.'),
    'F08': ('Single-Serve Stick Packs for Powders', 'Plan a narrow stick pack for drink mixes, powders or granules. Match the serving size, film width and seals to the packing line.'),
    'F09': ('Center-Seal Pillow Bags for Snacks', 'Plan a pillow bag for snacks or nuts. Review the back seam, end seals and print layout against your product and packing equipment.'),
    'B01': ('Custom Printed Folding Cartons', 'Compare paperboard folding cartons for retail products. Review the dieline, tuck or locking details, artwork and assembly with a sample.'),
    'B02': ('Tuck-Top Corrugated Mailer Boxes', 'Size a tuck-top corrugated mailer for a parcel or product set. Check the folded dimensions, insert clearance and closing sequence.'),
    'B03': ('Custom Rigid Gift and Presentation Boxes', 'Plan a rigid gift box around your product set and insert. Review the lid, wrap and finish, and see a presentation box from the portfolio.'),
    'B04': ('Regular Slotted Corrugated Shipping Cases', 'Plan a corrugated shipping case around a fixed pack count. Compare inside dimensions, board requirements and pallet layout for delivery.'),
    'B05': ('Printed Paperboard Sleeves for Trays and Tubs', 'Size an open-ended paperboard sleeve for a tray, tub or box. Check the fit, folds and visible artwork on a packed sample.'),
    'B06': ('Auto-Bottom Folding Cartons', 'Check whether a pre-glued auto-bottom carton suits your packing line. Review the base, product weight and assembly with a sample.'),
    'L01': ('Custom Product Labels on Rolls', 'Match printed roll labels to your jar, bottle or carton and labeling machine. Confirm label size, roll direction and the surface before quoting.'),
    'L02': ('Cold-Application Labels for Chilled Packs', 'Review roll labels for refrigerated containers. Distinguish the temperature at application from storage conditions and check adhesion on a sample.'),
    'L03': ('Tamper-Evident Seal Labels', 'Plan a seal label that shows evidence of opening. Review how it bridges the closure or carton flap and test it on the actual pack.'),
    'L04': ('Variable Information Labels for Cases', 'Match case and carton labels to the printer used for lot codes and product details. Plan the print area and check legibility on a sample.'),
    'L05': ('Wraparound Film Labels for Bottles and Jars', 'Plan a film label around a cylindrical jar or beverage bottle. Review the circumference, overlap and print layout with the labeling line.'),
    'R01': ('Protective Poly Bubble Bags', 'Compare open and flap-style bubble bags for parts or collectibles. Check usable dimensions after seams and fit inside the outer pack.'),
    'R02': ('Padded Bubble Mailers for Small Parcels', 'Select a padded envelope for a small parcel. Check internal space, flap closure and cushioning with the product inside.'),
    'R03': ('Corrugated Dividers for Jars and Bottles', 'Plan a corrugated divider grid for glass jars or bottles. Match cell size to the widest part of the container and check the full case.'),
    'R04': ('Custom Die-Cut Foam Inserts', 'Plan a shaped foam insert for a presentation box or protective pack. Identify contact points, clearance and cushioning requirements.'),
    'R05': ('Poly Mailers for Apparel and Soft Goods', 'Choose a lightweight poly mailer for clothing and soft goods. Measure the folded item and allow space for the flap and closure.'),
    'R07': ('Folded Board Inserts for Graded Cards', 'Plan a board cradle for a graded trading card slab. Check edge support, clearance and movement inside the outer mailer.'),
    'R08': ('Multi-Slab Mailers for Graded Trading Cards', 'Plan a divided mailer for several graded card cases. Compare compartment dimensions and check separation with a complete shipment.'),
    'W01': ('Pallet Stretch Film for Hand or Machine Use', 'Match stretch film to a pallet load and wrapping equipment. Review roll dimensions, application settings and load stability trials.'),
    'W02': ('Case Sealing Tape for Shipping Cartons', 'Choose case sealing tape for your carton surface and sealing equipment. Compare roll size, application conditions and adhesion checks.'),
    'W03': ('Pallet Covers for Packed Loads', 'Size a pallet cover around your load. Review the footprint, height and handling process to choose the dimensions and material.'),
    'W04': ('Corrugated Layer Pads for Pallets', 'Plan flat corrugated pads between layers of cases or products. Check the pallet footprint, layer pattern and handling requirements.'),
}

# Guide routes are shared between families, their formats and industry pages.
GUIDES = {
    'glass': ('custom-glass-jars-and-closures', 'How to match glass jars and closures'),
    'fill': ('custom-food-packaging-manufacturers-co-packers', 'Planning a packaging run with your co-packer'),
    'tins': ('custom-tins-tea-confectionery', 'Choosing a tin for tea or confectionery'),
    'coffee': ('coffee-packaging-degassing-valves', 'When to use a coffee bag with a valve'),
    'film': ('printed-stand-up-pouches-dry-foods', 'Planning printed pouches for dry foods'),
    'tools': ('standard-vs-custom-container-tooling', 'Comparing standard and custom tooling'),
    'minimums': ('custom-packaging-minimum-order-quantities', 'What sets your minimum order quantity'),
    'cards': ('packaging-trading-cards-graded-collectibles', 'Packing graded trading cards for shipping'),
    'costs': ('compare-delivered-packaging-costs', 'How to compare delivered packaging costs'),
    'supply': ('consolidate-packaging-suppliers', 'Coordinating multiple packaging suppliers'),
}

FAMILIES = {
    'glass-containers': ('Custom Glass Jars and Bottles', 'Compare glass jars and bottles for sauces, preserves, spices, oils and personal care. Plan neck finishes, matching lids, labels and cases.', 'glass',
        'For a chunky salsa, start with a <a href="/formats/wide-salsa-jar/">wide-mouth jar</a>. Ask the filler to check the finish drawing against the <a href="/formats/metal-lug-cap/">lug cap</a> and run a closing trial.'),
    'plastic-containers': ('Custom Plastic Jars, Bottles and Tubs', 'Compare PET jars and spice shakers, HDPE squeeze bottles and polypropylene tubs. Plan dispensing, closure fit and tooling for your product.', 'tools',
        'A <a href="/formats/wide-mouth-pet-jar/">wide-mouth PET jar</a> leaves room for a scoop. For a small serving of seasoning, compare a <a href="/formats/pet-spice-shaker/">PET shaker</a> with a dispensing top.'),
    'tin-containers': ('Custom Tea and Gift Tins', 'Compare round tea tins, double-lid caddies, gift tins and window lids. Plan dimensions, inserts and printed artwork around your product.', 'tins',
        'For a <a href="/formats/round-tea-tin/">round tea tin</a>, measure the filled pouch and allow for the lid. A <a href="/formats/double-lid-tea-caddy/">double-lid caddy</a> also needs clearance for the inner lid.'),
    'closures-seals': ('Caps, Lids and Seals for Jars and Bottles', 'Compare twist-off lug caps, screw lids, liners, shaker tops and dispensing caps. Check the container finish and closing process before production.', 'glass',
        'Compare a <a href="/formats/metal-lug-cap/">twist-off lug cap</a> with a <a href="/formats/metal-screw-lid/">continuous-thread lid</a>. Even when the diameters match, the two finishes require different necks.'),
    'films-rollstock': ('Packaging Films and Printed Rollstock','Compare laminated webs, flow wraps and barrier films. Specify roll width, print repeat, core size and sealing requirements.', 'film', 'Check the machine drawing before ordering film.'),
    'sleeves-bands': ('Shrink Sleeves, Stretch Sleeves and Cap Bands','Compare full-body shrink sleeves, partial sleeves, stretch sleeves and tamper-evident bands. Measure layflat width, cut length and container profile.', 'fill', 'Share a container drawing for a fit check.'),
    'pouches-rollstock': ('Custom Pouches and Bags', 'Compare printed stand-up pouches, zipper bags, coffee bags and rollstock. Plan barrier, artwork versions and seals around your filling line.', 'film',
        'A premade <a href="/formats/stand-up-pouch/">stand-up pouch</a> arrives ready to fill. A form-fill-seal machine makes packs from <a href="/formats/printed-rollstock/">printed rollstock</a>. Confirm the equipment and quantity per design before comparing quotes.'),
    'cartons-boxes': ('Custom Folding Cartons, Gift Boxes and Mailers', 'Compare folding cartons, rigid boxes, sleeves and corrugated mailers. Plan product fit, printed artwork, assembly and shipping protection.', 'minimums',
        'Test a <a href="/formats/folding-carton/">folding carton</a> on the packing line. If the product ships individually, check how it fits inside a <a href="/formats/tuck-top-corrugated-mailer/">corrugated mailer</a> with protection in place.'),
    'labels': ('Custom Roll Labels for Bottles, Jars and Boxes', 'Plan printed labels for jars, bottles and cartons. Compare roll direction, adhesives, cold application, seal labels and variable printing.', 'fill',
        'For <a href="/formats/product-roll-labels/">product labels on rolls</a>, mark which edge feeds first. If the container is already chilled, test a <a href="/formats/cold-application-roll-labels/">cold-application label</a> on the line.'),
    'protective-packaging': ('Protective Mailers, Dividers and Inserts', 'Compare bubble bags, mailers, foam inserts, bottle dividers and graded card packaging. Check cushioning, fit and movement in the finished parcel.', 'costs',
        'Use <a href="/formats/corrugated-divider-set/">corrugated dividers</a> to separate jars in a case. A <a href="/formats/die-cut-foam-insert/">shaped foam insert</a> can support the edges of an individual item.'),
    'warehouse-supplies': ('Pallet Wrap, Layer Pads and Case Sealing Tape', 'Plan warehouse packing supplies around your equipment. Compare hand and machine stretch film, carton tape, pallet covers and layer pads.', 'costs',
        'Start with the loaded pallet footprint for <a href="/formats/corrugated-layer-pad/">layer pads</a>, then check <a href="/formats/pallet-stretch-film/">stretch film</a> against the load height and wrapping equipment.'),
}

INDUSTRIES = {
    'food-beverage': ('Custom Food Packaging for Brands and Co-Packers', 'Plan custom jars, lids, pouches, labels and cartons with your food manufacturer or co-packer. Check filling line fit and download a packaging brief.', 'fill',
        'Compare a <a href="/formats/spice-jar/">spice jar</a> with a <a href="/formats/stand-up-pouch/">stand-up pouch</a> for the same seasoning. See the <a href="/portfolio/#orika-pouch">Orika pouch</a> and <a href="/portfolio/#orika-jars">seasoning jars</a>.'),
    'beauty-home': ('Custom Beauty and Home Fragrance Packaging', 'Compare containers, dispensing tops, labels and presentation boxes for personal care and home fragrance. Plan formula tests and finishes.', 'tools',
        'Check a <a href="/formats/dropper-bottle/">dropper bottle</a> with the actual serum. For a gift set, measure the closed pack before sizing a <a href="/formats/rigid-gift-box/">rigid presentation box</a>.'),
    'products-fulfillment': ('Custom Shipping and Fulfillment Packaging', 'Choose mailers, cartons, protective inserts and packing supplies for consumer goods and ecommerce fulfillment. Plan the packing sequence and delivery.', 'costs',
        'Compare a <a href="/formats/poly-mailer/">poly mailer</a> for soft goods with a <a href="/formats/tuck-top-corrugated-mailer/">corrugated mailer</a> for items that need rigid support.'),
}

# These are related formats for comparison, not specifications for a client's project.
PROJECTS = {
    'rune-hair-oil': 'folding-carton', 'rune-scalp-serum': 'dropper-bottle',
    'boleon': 'product-roll-labels', 'royal': 'rigid-gift-box', 'artika': 'folding-carton',
    'fedon': 'printed-rollstock', 'orika-pouch': 'stand-up-pouch', 'orika-jars': 'spice-jar',
    'the-better-flour': 'zipper-pouch',
    'dd': 'wraparound-film-label', 'tiramisu': 'product-roll-labels',
    'pinaq': None,  # No equivalent sheet format in the catalogue.
}

def guide(key):
    slug, label = GUIDES[key]
    return f'<a href="/articles/{slug}/">{label}</a>'

def advice(row):
    return f'<div class="buyer-links"><p>{row[3]}</p><p>{guide(row[2])}</p></div>'

def format_links(category, product, projects):
    key = product['id'][3:]
    choice = {
        'F02': 'coffee', 'F05': 'coffee', 'F07': 'coffee', 'F04': 'fill',
        'F08': 'fill', 'F09': 'fill', 'G09': 'fill', 'G06': 'tools', 'G10': 'supply',
        'P03': 'fill', 'P07': 'fill', 'L01': 'supply', 'L04': 'supply',
        'C03': 'fill', 'C06': 'supply', 'C07': 'supply', 'B04': 'costs', 'B06': 'supply',
        'R07': 'cards', 'R08': 'cards', 'R01': 'cards', 'R03': 'glass',
    }.get(key, FAMILIES[category['id']][2])
    links = [guide(choice)]
    for anchor, brand, title, *_ in projects:
        if PROJECTS[anchor] == product['slug']:
            article = '' if brand.lower().startswith('the ') else 'the '
            links.append(f'<a href="/portfolio/#{anchor}">View {article}{escape(brand)} {escape(title.lower())}</a>')
    return '<div class="buyer-links">' + ''.join(f'<p>{link}</p>' for link in links) + '</div>'
