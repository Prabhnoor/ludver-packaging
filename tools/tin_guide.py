"""Tin size references, finish examples and ordering guidance."""
from html import escape
from urllib.parse import urlencode

# Nominal mm from the round, rectangular and square Tin Star charts, Dec 2026.
# Keep each row in source order. Its position is part of the public Ludver ID.
# Square rows store one side and height. Codes are not supplier part numbers.
SIZES = {
    'Round': [(76, 35), (95, 29), (59, 90), (67, 196), (86, 203),
              (108, 254), (95, 292), (95, 122), (108, 121), (108, 125),
              (108, 161), (76, 180), (96, 191), (165, 50), (127, 57)],
    'Rectangular': [(550, 220, 155), (455, 305, 175), (270, 168, 65),
                    (150, 57, 165), (108, 70, 165), (98, 43, 165), (100, 42, 130),
                    (95, 48, 143), (324, 210, 130), (200, 160, 82), (178, 127, 30),
                    (105, 78, 30), (185, 131, 43), (225, 175, 30), (185, 158, 70),
                    (273, 173, 29), (238, 102, 54)],
    'Square': [(187, 300), (90, 222), (86, 149), (67, 120), (64.5, 128), (60, 114),
               (102, 156), (54, 16), (102, 135), (187, 51), (216, 38), (98, 29)]
}
# U1260, U1262, U1251, U1250H6 and U2101 have inconsistent product listings.
CHECK_DRAWING = {'RD03', 'RD05', 'RD09', 'RD11', 'SQ11'}
PREFIX = {'Round': 'RD', 'Rectangular': 'RT', 'Square': 'SQ'}

MINIMUMS = ('For printed tinplate, allow roughly 3,000–5,000 units for larger tins '
            'and around 10,000 for smaller tins. We’ll confirm the minimum for each '
            'design after reviewing the size, print setup and finish.')

FINISHES = [
    ('long-biscuit', 'Full-colour offset', 'Use four-colour (CMYK) printing for scenes and illustrations. The artwork goes onto flat metal sheets before forming.'),
    ('slim-wine', 'Matte & spot gloss', 'Keep the background soft and highlight a logo or pattern with selective shine. Ask us to check the artwork and varnish alignment.'),
    ('round-tea', 'High gloss', 'A glossy clear coat reflects light across the whole surface. Compare it with a matte proof under retail lighting.'),
    ('embossed-mint', 'Embossing & debossing', 'Raise a wordmark or press a detail into the lid. We’ll check depth, spacing and tooling against the lid profile.'),
    ('window-cookie', 'Metallic effects', 'Let the base metal show through parts of the design. An opaque white layer underneath other areas keeps their colours solid.'),
    ('square-chocolate', 'Interior coatings', 'Choose the inside finish around the contents and any tray or liner. For direct food contact, ask for documentation for your intended use.'),
]

FAQ = [
    ('Can I use an existing tin size with my own artwork?', 'Yes. Start with a shape and a size from the finder. We’ll check the tool and lid, then supply the artwork layout for that construction. Allow space for the seam, opening and rolled edges.'),
    ('What if I need a different size or shape?', 'Send a drawing or sample and mark the dimensions that must stay fixed. We can compare a new tool with an existing body and a fitted insert. Ask for tooling costs and sample timing separately.'),
    ('How many printed tins should I order?', MINIMUMS),
    ('How much tea or coffee will fit?', 'The same weight of loose leaves, ground coffee and whole beans can take up very different amounts of space. Measure a filled pouch, including the folded seal, and test it under the closed lid.'),
    ('Can food touch the inside of the tin?', 'Tell us the food, destination market, storage conditions and whether it sits in a separate pack. We’ll review the proposed coating and supporting documents for that application before you approve the tin.'),
    ('How do I choose between printing the lid and the whole tin?', 'A shared body and different printed lids can distinguish flavours. For a continuous illustration, request a printed body and lid and check where the artwork meets the seam.'),
    ('Why ask for a metal proof?', 'Paper and metal reflect light differently. A metal proof shows how the inks, base colour and varnish look together. Ask for its separate cost and timing before committing to the run.'),
    ('Can I combine embossing with spot gloss?', 'Mark the raised and glossy areas on separate artwork layers. We’ll check whether the lid shape, distances from the edge and alignment tolerances allow both effects.'),
    ('Can you add an insert or divider?', 'Share the size and arrangement of each item. A divided tray can separate chocolates, while a fitted insert can support a bottle. Test the assembled pack for movement and lid clearance.'),
    ('What should I check on a sample?', 'Pack your product, close and reopen the tin, then check the corners, insert fit and lid clearance. Review colour, artwork alignment and surface finish on the decorated sample.')
]


def quote_link(description):
    return '/quote/?' + escape(urlencode({'family': 'Tin containers', 'format': description}))


def size_rows(shape):
    rows = []
    for index, dims in sorted(enumerate(SIZES[shape], 1), key=lambda pair: pair[1]):
        code = f'{PREFIX[shape]}{index:02}'
        values = (dims[0], *dims) if shape == 'Square' else dims
        label = ('Ø ' if shape == 'Round' else '') + ' × '.join(map(str, values)) + ' mm'
        pending = code in CHECK_DRAWING
        note = ' · Check drawing' if pending else ''
        url = quote_link(f'{shape} tin LD-{code}, nominal {label}{note}')
        rows.append(f'''<a href="{url}" data-mm="{' '.join(map(str, dims))}" data-check="{int(pending)}" class="tin-size">
          <span><b>{label}</b><small>LD-{code}{note}</small></span>
          <span>Request quote ↗</span></a>''')
    return ''.join(rows)


def finder():
    groups = ''.join(f'<div data-shape="{s}"><h3>{s}</h3>{size_rows(s)}</div>' for s in SIZES)
    shapes = ''.join(f'<button type="button" aria-pressed="{str(i == 0).lower()}">{s}</button>'
                     for i, s in enumerate(SIZES))
    return f'''<section class="section rule" id="tin-sizes" aria-labelledby="size-heading"><div class="wrap">
      <div class="section-head"><div><p class="eyebrow">Standard sizes</p><h2 id="size-heading">Find a tin size</h2></div>
      <p>Compare 44 reference sizes. Dimensions are nominal. We’ll confirm tooling, inside clearance and lid fit against a drawing before quoting.</p></div>
      <div class="tin-finder">
        <div class="tin-input">
          <div hidden id="tin-controls">
            <div class="tin-control-line"><strong>Shape</strong><div role="group" aria-label="Measurement unit">
              <button type="button" aria-pressed="true">mm</button><button type="button" aria-pressed="false">in</button>
            </div></div>
            <div class="tin-shapes" role="group" aria-label="Tin shape">{shapes}</div>
            <p>Enter minimum tin dimensions, including space for the insert and lid. Leave fields blank to browse.</p>
            <div id="tin-fields"></div><button id="tin-clear" type="button">Clear dimensions</button>
          </div>
          <div class="tin-custom"><h3>Custom tooling</h3>
          <p>Need a different profile? We can compare an existing tool with a new body or lid and quote the tooling separately.</p>
          <a id="tin-custom-link" href="{quote_link('Custom tin tooling')}">Request a custom size ↗</a></div>
        </div>
        <div class="tin-output">
          <p id="tin-status" role="status" hidden></p>
          <div class="tin-results">{groups}</div>
          <button type="button" id="tin-more" hidden>Show more sizes</button>
          <p class="tin-footnote">Sizes marked “Check drawing” need confirmation and are excluded from suggested matches.</p>
        </div>
      </div></div></section>'''


def guide():
    finishes = ''.join(f'''<article><div><img src="/assets/tins/{key}.webp" width="1448" height="1086"
        alt="" loading="lazy"></div><h3>{escape(name)}</h3><p>{escape(text)}</p></article>'''
        for key, name, text in FINISHES)
    questions = ''.join(f'<details><summary>{escape(q)}</summary><p>{escape(a)}</p></details>' for q, a in FAQ)
    return f'''<section id="tin-finishes" class="section rule"><div class="wrap">
      <div class="section-head"><div><p class="eyebrow">Decoration</p><h2>Printing &amp; finishes</h2></div>
      <p>Compare these illustrative finishes, then ask for a sample on your chosen tin. We’ll confirm which effects work together, including specialty crackle or wrinkle varnishes.</p></div>
      <div class="tin-finishes">{finishes}</div></div></section>
      <section id="tin-minimums" class="section dark"><div class="wrap">
        <p class="eyebrow">Minimum order guidance</p><h2>Planning a printed run</h2>
        <div class="tin-volumes"><div><strong>3,000–5,000</strong> Larger tins</div><div><strong>10,000</strong> Smaller tins</div>
        <p>Approximate units for printed tinplate. Tell us how many you need per design. We’ll confirm the minimum for the size, tooling and print setup.</p></div>
      </div></section>
      <section id="tin-faq" class="section"><div class="wrap questions"><p class="eyebrow">Tin FAQ</p>
      <h2>Questions about custom tins</h2>{questions}</div></section>'''
