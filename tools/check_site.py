#!/usr/bin/env python3
from pathlib import Path
from offices import OFFICES
from datetime import datetime
from html.parser import HTMLParser
from urllib.parse import urljoin,urlsplit,unquote,parse_qs
from collections import Counter
import json,re,xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
class Page(HTMLParser):
 def __init__(self):super().__init__();self.ids=[];self.links=[];self.assets=[];self.h1=0;self.canonical=[];self.meta={};self.menu_links=[];self.in_panel=False;self.in_group=False;self.container_links=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='details' and 'packaging-menu' in a.get('class','').split():self.in_panel=True
  if self.in_panel and tag=='div' and a.get('aria-labelledby')=='containers-heading':self.in_group=True
  if self.in_panel and tag=='a':
   self.menu_links.append(a.get('href'))
   if self.in_group:self.container_links.append(a.get('href'))
  if tag=='meta':self.meta.setdefault(a.get('property') or a.get('name'),[]).append(a.get('content'))
  if 'id' in a:self.ids.append(a['id'])
  if tag=='h1':self.h1+=1
  if tag=='a' and 'href' in a:self.links.append(a['href'])
  if tag=='img':
   assert 'alt' in a,'Image missing alt'
   assert 'width' in a and 'height' in a,'Image missing intrinsic dimensions'
  if tag in ['img','script'] and 'src' in a:self.assets.append(a['src'])
  if tag=='link':
   if a.get('rel')=='canonical':self.canonical.append(a['href'])
   elif a.get('rel') in ['stylesheet','icon','apple-touch-icon']:self.assets.append(a['href'])
 def handle_endtag(self,tag):
  if tag=='div':self.in_group=False
  if tag=='details':self.in_panel=False
pages={}
for file in ROOT.rglob('*.html'):
 if 'site-source' in file.parts:continue
 p=Page();p.feed(file.read_text());pages[file]=p
 assert p.h1==1,(str(file),'H1 count',p.h1)
 assert all(n==1 for n in Counter(p.ids).values()),('Duplicate IDs',str(file))
 assert len(p.canonical)==1,('Canonical missing',str(file))
 assert p.meta.get('og:image')==['https://ludver.com/assets/ludver-share-logo-v2.png'],('Share logo missing or duplicated',str(file))
 assert p.meta.get('twitter:image')==p.meta.get('og:image:secure_url')==p.meta['og:image'],('Share images disagree',str(file))
 assert p.meta.get('og:image:type')==['image/png'] and p.meta.get('og:image:width')==['1200'] and p.meta.get('og:image:height')==['630'],('Share image metadata',str(file))
 assert p.meta.get('og:image:alt')==p.meta.get('twitter:image:alt')==['Ludver Packaging logo'],('Share image alt',file)
 assert p.assets.count('/assets/ludver-logo.svg')==2,('Missing header or footer logo',file)
 assert '/assets/apple-touch-icon.png' in p.assets and any(urlsplit(a).path=='/assets/favicon.svg' for a in p.assets),('Site icons',file)
config=(ROOT/'site-config.js').read_text()
email=re.search(r'enquiryAddress:\s*"([^"]+)"',config).group(1)
for slug in ('privacy-policy','terms-and-conditions'):
 assert f'https://ludver.com/{slug}/' in (ROOT/'sitemap.xml').read_text()
 policy=pages[ROOT/slug/'index.html']
 assert 'mailto:'+email in policy.links
 assert 'https://ludver.com/'+slug+'/' in policy.canonical
 sections=re.findall(r'<section id="([^"]+)">',(ROOT/slug/'index.html').read_text())
 index=(ROOT/slug/'index.html').read_text().split('<details class="policy-index"',1)[1].split('</details>',1)[0]
 assert sections and sections==re.findall(r'href="#([^"]+)"',index),slug
assert {'/privacy-policy/#drafts','/terms-and-conditions/#quotes'}.issubset(pages[ROOT/'quote/index.html'].links)
about=(ROOT/'about/index.html').read_text()
assert len({office.email.lower() for office in OFFICES})==len(OFFICES)==3
for office in OFFICES:
 card=about.split(f'<article id="{office.anchor}">',1)[1].split('</article>',1)[0]
 assert '<br>'.join(office.mailing_lines) in card and f'href="mailto:{office.email}"' in card
for file,p in pages.items():
 footer=file.read_text().split('<footer class="global-footer">',1)[1].split('</footer>')[0]
 for office in OFFICES:
  assert footer.count(f'href="/about/#{office.anchor}"')==1,file
  assert footer.count(f'href="mailto:{office.email}"')==1,file
 assert footer.count('href="/privacy-policy/"')==footer.count('href="/terms-and-conditions/"')==1,file
 for href in p.links:
  if href.startswith('https://mail.google.com/mail/'):
   assert parse_qs(urlsplit(href).query).get('to')==[email],('Enquiry fallback mismatch',str(file))
 route='/'+file.relative_to(ROOT).as_posix()
 for value in p.links+p.assets:
  url=urlsplit(urljoin('https://ludver.com'+route,value))
  if url.netloc!='ludver.com':continue
  path=unquote(url.path)
  target=ROOT/path.lstrip('/')
  if path.endswith('/'):target=target/'index.html'
  assert target.is_file(),('Missing local link/asset',str(file),value,str(target))
  if url.fragment and target in pages:assert unquote(url.fragment) in pages[target].ids,('Missing anchor',str(file),value)
urls=[node.text for node in ET.parse(ROOT/'sitemap.xml').iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
assert len(urls)==119 and len(set(urls))==119,('Sitemap',len(urls))
for file, parsed in pages.items():
 if file.name=='404.html':
  assert '/assets/analytics.js' not in file.read_text()
  continue
 content=file.read_text()
 assert '&lt;a href=' not in content, ('Escaped link',file)
 assert content.count('/assets/analytics.js?') == content.count('data-privacy-settings') == 1
 assert 'googletagmanager.com' not in content
 assert 'data-decision="allow"' in content and 'data-decision="deny"' in content
 markup=[json.loads(block) for block in re.findall('<script type="application/ld\\+json">(.*?)</script>',content)]
 if file==ROOT/'index.html':
  assert markup[0]['logo']=='https://ludver.com/assets/ludver-logo.svg'
  assert markup[0]['@type']=='Organization' and markup[0]['url']=='https://ludver.com/'
  assert {(a['addressCountry'],a['postalCode'],a['email']) for a in markup[0]['address']}=={(o.code,o.postal_code,o.email) for o in OFFICES}
 elif 'breadcrumbs' in content:
  assert len(markup)==1 and markup[0]['@type']=='BreadcrumbList'
  entries=markup[0]['itemListElement']
  assert len(entries)>=2 and [x['position'] for x in entries]==list(range(1,len(entries)+1))
  assert all(x['item'].startswith('https://ludver.com/') for x in entries[:-1])
for field in ['description','og:title']:
 assert len({p.meta[field][0] for f,p in pages.items() if f.name!='404.html'})==119
assert '/packaging/labels/studio/' in pages[ROOT/'packaging/labels/index.html'].links
assert 'https://ludver.com/packaging/labels/studio/' in urls
assert len(pages)==120,('Generated pages',len(pages))
data=json.loads((ROOT/'catalogue-data.json').read_text());products=[p for c in data['categories'] for p in c['products']]
assert len(data['categories'])==11 and len(products)==80
assert len(list((ROOT/'assets/catalogue').glob('*.webp')))==91
container_urls=['/packaging/'+slug+'/' for slug in ('glass-containers','plastic-containers','tin-containers','closures-seals')]
expected_menu=['/packaging/']+container_urls+['/packaging/'+slug+'/' for slug in ('flexible-packaging-labels','labels','sleeves-bands','pouches-rollstock','films-rollstock','cartons-boxes','protective-packaging')]
assert 'https://ludver.com/packaging/warehouse-supplies/' in urls
for file,page in pages.items():
 assert 'containers-heading' in page.ids and page.container_links==container_urls,('Containers group',file)
 assert page.menu_links==expected_menu,('Packaging menu',file)
assert [len(c['products']) for c in data['categories']]==[10,7,7,7,11,4,12,5,6,7,4]
assert len({p['sampleCheck'] for p in products if p.get('sampleCheck')})==80
for product in products:
 content=(ROOT/'formats'/product['slug']/'index.html').read_text()
 assert re.search(r'<div class="buyer-links"><p><a href="/articles/',content)
 assert product['specLabel'] and ('?product='+product['id']+'&amp;mode=match') in content
 if product.get('sampleCheck'):
  assert 'What to check on a sample' in content and len(product['quoteQuestions'])==3
 refs=re.findall(r'data-add-product="([^"]+)"',content)
 assert len(refs)==len(set(refs))==4 and refs[0]==product['id']
 assert set(refs).issubset({p['id'] for p in products})
examples = {v["file"] for p in products for v in p.get("views", [])}
examples.update(c["heroView"]["file"] for c in data["categories"] if "heroView" in c)
assert examples == {f.name for f in (ROOT/"assets/examples").glob("*.webp")}
for p in products:
 if p.get("views"):
  page = (ROOT/"formats"/p["slug"]/"index.html").read_text()
  assert page.count("data-caption=") == len(p["views"]) + 1 and "data-gallery" in page
assert len({p['id'] for p in products})==len(products)
assert len({p['slug'] for p in products})==len(products)
assert set(urls)=={p.canonical[0] for f,p in pages.items() if f.name!='404.html'}
assert (ROOT/'CNAME').read_text().strip()=='ludver.com' and (ROOT/'.nojekyll').is_file()
logo=ET.parse(ROOT/'assets/ludver-logo.svg').getroot()
assert (logo.get('width'),logo.get('height'))==('980','340'), 'Logo dimensions'
touch_icon=(ROOT/'assets/apple-touch-icon.png').read_bytes()
assert touch_icon.startswith(b'\x89PNG\r\n\x1a\n') and touch_icon[16:24]==(180).to_bytes(4,'big')*2, 'Touch icon dimensions'
share_image=(ROOT/'assets/ludver-share-logo-v2.png').read_bytes()
assert share_image[:8]==b'\x89PNG\r\n\x1a\n' and int.from_bytes(share_image[16:20],'big')==1200 and int.from_bytes(share_image[20:24],'big')==630,'Share logo dimensions'
assert not any('Triumph' in f.read_text() or '$500k' in f.read_text() for f in pages)
assert len(list((ROOT/'assets/articles').glob('*.webp'))) == 20
articles = list((ROOT/'articles').glob('*/index.html'))
assert len(articles)==10
dates=set()
for f in articles:
 content=f.read_text()
 label=re.search(r'Editorial date (\d+ \w+ 2026)',content).group(1)
 dates.add(datetime.strptime(label,'%d %B %Y'))
 assert content.count('data-add-product=')==3 and 'datePublished' not in content
assert len(dates)==10 and {d.month for d in dates}==set(range(6,12))
journal=(ROOT/'articles/index.html').read_text()
assert '2026 collection' in journal
assert re.findall(r'\d+ \w+ 2026',journal)==[d.strftime('%d %B %Y') for d in sorted(dates, reverse=True)]
for f in pages:
 content=f.read_text()
 assert 'href="/articles/"' not in content.split('</header>')[0],f
 resources=content.split('<strong>Resources</strong>')[1].split('</div>')[0]
 assert resources.count('href="/articles/"')==1,f
 for route in ('faq','minimums-by-product','articles','portfolio','china-vs-usa-manufacturing'):
  assert f'href="/{route}/"' in f.read_text().split('<footer')[1]
portfolio=(ROOT/'portfolio/index.html').read_text().split('<main',1)[1].split('</main>',1)[0]
assert 'id="projects"' in portfolio and '>Ludver Projects</h1>' in portfolio
assert 'id="partners"' not in portfolio and 'partner showcase' not in portfolio.lower()
assert 'href="/quote/?mode=match"' in portfolio
images=re.findall(r'src="/assets/portfolio/([^"?]+\.webp)(?:\?[^"]+)?"',portfolio)
captions=re.findall(r'<figcaption><strong>[^<]+</strong><span>[^<]+</span></figcaption>',portfolio)
assert len(images)==len(set(images))
for card in re.findall(r'<figure id=".*?</figure>',portfolio,re.S):
 assert card.count('class="work-photo"') >= (2 if 'work-gallery' in card else 1)
assert len(captions)==portfolio.count('<figure id="')>0
from seo import PROJECTS
for anchor,slug in PROJECTS.items():
 assert f'<figure id="{anchor}">' in portfolio
 assert '/portfolio/#'+anchor in (ROOT/'formats'/slug/'index.html').read_text()
assert set(images)=={f.name for f in (ROOT/'assets/portfolio').glob('*.webp')}
assert '.jpg' not in portfolio.lower() and 'download' not in portfolio
assert (ROOT/'minimums-by-product/index.html').read_text().count('data-units=')==8
assert all(country in (ROOT/'faq/index.html').read_text() for country in ('China','Vietnam','Malaysia','India','Canada','USA'))
home=(ROOT/'index.html').read_text()
assert 'Request a factory-direct quote' in home
featured=re.findall(r'class="spotlight-item" href="/formats/([^/]+)/"',home)
assert len(set(featured))==len(featured)==6
assert len({c['id'] for c in data['categories'] for item in c['products'] if item['slug'] in featured})==6
assert home.index('class="rule principles"') < home.index('id="featured"') < home.index('category-grid home-families')
print('PASS: 120 pages, 119 sitemap entries, legal links, grouped menus with flexible division, 80 formats, 91 catalogue images, local links, brand cards and Pages files.')
