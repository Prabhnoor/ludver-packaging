#!/usr/bin/env python3
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urljoin,urlsplit,unquote,parse_qs
from collections import Counter
import json,re,xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
class Page(HTMLParser):
 def __init__(self):super().__init__();self.ids=[];self.links=[];self.assets=[];self.h1=0;self.canonical=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a:self.ids.append(a['id'])
  if tag=='h1':self.h1+=1
  if tag=='a' and 'href' in a:self.links.append(a['href'])
  if tag=='img':
   assert 'alt' in a,'Image missing alt'
   assert 'width' in a and 'height' in a,'Image missing intrinsic dimensions'
  if tag in ['img','script'] and 'src' in a:self.assets.append(a['src'])
  if tag=='link':
   if a.get('rel')=='canonical':self.canonical.append(a['href'])
   elif a.get('rel') in ['stylesheet','icon']:self.assets.append(a['href'])
pages={}
for file in ROOT.rglob('*.html'):
 if 'site-source' in file.parts:continue
 p=Page();p.feed(file.read_text());pages[file]=p
 assert p.h1==1,(str(file),'H1 count',p.h1)
 assert all(n==1 for n in Counter(p.ids).values()),('Duplicate IDs',str(file))
 assert len(p.canonical)==1,('Canonical missing',str(file))
config=(ROOT/'site-config.js').read_text()
email=re.search(r'enquiryAddress:\s*"([^"]+)"',config).group(1)
for file,p in pages.items():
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
assert len(urls)==49 and len(set(urls))==49,('Sitemap',len(urls))
assert len(pages)==50,('Generated pages',len(pages))
data=json.loads((ROOT/'catalogue-data.json').read_text());products=[p for c in data['categories'] for p in c['products']]
assert len(data['categories'])==8 and len(products)==32
assert len(list((ROOT/'assets/catalogue').glob('*.webp')))==40
assert (ROOT/'CNAME').read_text().strip()=='ludver.com' and (ROOT/'.nojekyll').is_file()
assert not any('Triumph' in f.read_text() or '$500k' in f.read_text() for f in pages)
print('PASS: all50 HTML pages, one H1 and unique IDs per page, local links/anchors/assets,49 unique canonical sitemap URLs,32 formats/40 images, Pages files and public-copy screen.')
