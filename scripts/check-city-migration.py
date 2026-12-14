from pathlib import Path
from lxml import html,etree
import json,hashlib,re
R=Path(__file__).resolve().parents[1];D=R/'dist';S=R/'scripts'
plan=json.loads((S/'city-seo-keywords.json').read_text());mapping=json.loads((S/'city-url-migration.json').read_text());protected=json.loads((S/'city-content-protection.json').read_text())

def restore_menu_labels(raw):
 # Normalize only the four explicitly authorized header/footer labels.
 def scope(m):
  tag=m[1]
  def anchor(a):
   text=a[3];href=a[2]
   if href.endswith('china-police-certificate.html') and text=='China Police Certificate':text='China Police Clearance Certificate'
   elif href.endswith('how-to-police-certificate.html'):
    if tag=='header' and text=='How to Apply for a China Police Certificate':text='How to Apply for a China Police Clearance Certificate'
    elif tag=='footer' and text=='China Police Certificate':text='China Police Clearance Certificate'
   return a[1]+text+a[4]
  return re.sub(r'(<a\b[^>]*href="([^"]+)"[^>]*>)([^<]*)(</a>)',anchor,m[0])
 return re.sub(r'<(header|footer)\b[^>]*>.*?</\1>',scope,raw.decode('utf-8'),flags=re.S).encode('utf-8')

def normalize(raw):
 t=html.fromstring(restore_menu_labels(raw))
 for e in t.xpath('//head | //h1'):e.getparent().remove(e)
 for e in t.xpath('//*[@href]'):
  v=e.get('href')
  v=v.replace('document-authentication.html','authentication.html')
  if v=='/' or v.startswith(('/#','/?')):v='index.html'+v[1:]
  v=v.replace('china-police-certificate.html','police-clearance.html')
  # Authorized global navigation href change; all original body hashes stay fixed.
  v=v.replace('how-to-get-an-apostille-in-china.html','how-to-apostille.html')
  for a,b in mapping.items():v=v.replace(a,b)
  # Preserve original protected body hashes across the authorized URL-only migration.
  for c in plan:
   v=v.replace(c+'-police-clearance-certificate-for-foreigners.html',c+'-police-clearance-certificate-guide.html')
  v=v.replace('china-police-certificate-samples.html','police-certificate-format.html')
  e.set('href',v)
 return etree.tostring(t,method='c14n')
for c,v in plan.items():
 p=D/v['new_url'].lstrip('/');t=html.parse(str(p));url='https://chinaattest.com'+v['new_url']
 assert not (D/v['old_url'].lstrip('/')).exists()
 assert t.xpath('//title/text()')==[v['title']]
 assert t.xpath('//h1/text()')==[v['h1']]
 assert t.xpath('//meta[@name="description"]/@content')==[v['description']]
 assert t.xpath('//link[@rel="canonical"]/@href')==[url]
 for raw in t.xpath('//script[@type="application/ld+json"]/text()'):
  x=json.loads(raw)
  if x.get('@type')=='Article':
   assert x['url']==url and x['@id']==url+'#article' and x['mainEntityOfPage']['@id']==url
   assert x['headline']==v['h1'] and x['description']==v['description']
 for p in [p,S/f'{c}-guide-source.html']:
  assert hashlib.sha256(normalize(p.read_bytes())).hexdigest()==protected[c]['sha256'],str(p)
 assert 'China Police Certificate' in v['primary_keywords']
 assert 140<=len(v['description'])<=165,(c,len(v['description']))
for p in D.rglob('*'):
 if p.suffix in ['.html','.json','.xml','.js']:
  for old in mapping:assert old not in p.read_text(),str(p)
original=json.loads((R/'ORIGINAL-FILE-HASHES.json').read_text())
for rel,digest in original.items():
 if 'other-cities' in rel or rel.startswith('dist/') and Path(rel).suffix in ['.css','.js','.png','.webp','.svg','.jpg']:
  raw=(R/rel).read_bytes()
  if 'other-cities' in rel:
   raw=restore_menu_labels(raw)
   raw=raw.replace(b'href="document-authentication.html"',b'href="authentication.html"')
   raw=re.sub(rb'(href=")/([#?][^"]*)?(")',lambda m:m[1]+b'index.html'+(m[2] or b'')+m[3],raw)
   raw=raw.replace(b'href="china-police-certificate.html"',b'href="police-clearance.html"')
   raw=raw.replace(b'https://chinaattest.com/china-police-certificate.html',b'https://chinaattest.com/police-clearance.html')
   raw=raw.replace(b'href="how-to-get-an-apostille-in-china.html"',b'href="how-to-apostille.html"')
  assert hashlib.sha256(raw).hexdigest()==digest,rel
print('PASS: 16 source + published protected body snapshots; SEO/schema/canonical; keyword plans; no old internal URL; Other Cities content protected (authorized navigation href normalized); static assets byte-identical.')
