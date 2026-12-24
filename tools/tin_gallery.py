"""Illustrative packaging concepts on the tin family page."""
from html import escape

GROUPS = {
    'Biscuits & cookies': [
        ('window-cookie', 'Window-lid cookie tin'),
        ('square-biscuit', 'Square biscuit tin'),
        ('long-biscuit', 'Long biscuit gift tin')],
    'Candy & mints': [
        ('round-mint', 'Round pocket tin'),
        ('embossed-mint', 'Embossed mint tin'),
        ('triangle-mint', 'Triangular mint tin')],
    'Chocolate': [
        ('square-chocolate', 'Square truffle box'),
        ('chocolate-assortment', 'Chocolate assortment tin'),
        ('heart-chocolate', 'Heart-shaped praline tin')],
    'Coffee': [
        ('clasp-coffee', 'Clasp coffee canister'),
        ('oval-coffee', 'Oval coffee canister'),
        ('coffee-sampler', 'Coffee sampler tin')],
    'Tea': [
        ('round-tea', 'Round tea caddy'),
        ('square-tea', 'Square tea caddy'),
        ('tea-sachet', 'Tea sachet box')],
    'Pet treats': [
        ('large-bone', 'Dog biscuit tin'),
        ('pet-tub', 'Cat treat tub')],
    'Wine & bottle gifts': [
        ('round-wine', 'Round bottle tin'),
        ('slim-wine', 'Slim bottle case'),
        ('presentation-box', 'Presentation box')],
}


def render():
    filters = ['<button type="button" aria-pressed="true">All designs</button>']
    cards = []
    for group, items in GROUPS.items():
        filters.append(f'<button type="button" aria-pressed="false">{escape(group)}</button>')
        for key, name in items:
            cards.append(f"""<a href="/assets/tins/{key}.webp" data-group="{escape(group)}">
              <img src="/assets/tins/{key}.webp" width="1448" height="1086" loading="lazy" alt="">
              <span>{escape(name)}</span></a>""")
    return f"""<section class="section rule" id="tin-designs" aria-labelledby="tin-heading">
      <div class="wrap">
        <div class="section-head"><div><p class="eyebrow">Design gallery</p>
        <h2 id="tin-heading">Tins by use</h2></div>
        <p>Explore lid styles, shapes and finishes. These concept renders illustrate design options. We’ll confirm dimensions and finishes for your product.</p></div>
        <div class="tin-filters" role="group" aria-label="Filter tins by use" hidden>{''.join(filters)}</div>
        <div class="tin-grid">{''.join(cards)}</div>
        <dialog aria-labelledby="tin-title"><img width="1448" height="1086" alt=""><div>
          <button type="button" aria-label="Previous design">←</button>
          <span id="tin-title" aria-live="polite"></span>
          <button type="button" aria-label="Next design">→</button>
          <button type="button" aria-label="Close" autofocus>×</button>
        </div></dialog>
      </div>
      <script src="/assets/tins.js?v=2" defer></script>
    </section>"""
