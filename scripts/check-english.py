"""Verify every original English page, shared asset and local reference."""
from pathlib import Path
from lxml import html
from urllib.parse import urlsplit,urljoin,unquote
import json,hashlib,re
ROOT=Path(__file__).resolve().parents[1];D=ROOT/'dist';S=ROOT/'scripts'
def signature(p):
 t=html.parse(str(p));schemas=[json.loads(e.text) for e in t.xpath('//script[@type="application/ld+json"]')]
 def english(v):
  if isinstance(v,dict):
   if v.get('@type')=='WebSite' and 'inLanguage' in v:v['inLanguage']=['en']
   for x in v.values():english(x)
  elif isinstance(v,list):
   for x in v:english(x)
 english(schemas)
 return {'meta':[(e.tag,sorted(e.attrib.items()),e.text) for e in t.xpath('//head/title | //head/meta | //head/link[@rel="canonical"]')], 'main':[' '.join(''.join(x.itertext()).split()) for x in t.xpath('//main')], 'schemas':schemas}

expected=json.loads((S/'english-baseline.json').read_text())
actual={str(p.relative_to(D)) for p in D.rglob('*.html')}
assert actual==set(expected),'English page inventory changed'
refs=0
for rel,baseline in expected.items():
 p=D/rel;t=html.parse(str(p));current=json.loads(json.dumps(signature(p)))
 current['meta'].sort(key=str);baseline['meta'].sort(key=str)
 if rel=='how-to-apostille.html':
  # Collection content comes from validated article records; keep its SEO metadata frozen.
  from check_apostille_listing import validate_apostille_listing
  validate_apostille_listing()
  assert current['meta']==baseline['meta'],'Listing SEO metadata changed: '+rel
 else:
  assert current==baseline,'English metadata, body or schema changed: '+rel
 assert t.getroot().get('lang')=='en',rel
 assert not t.xpath('//link[@hreflang] | //*[contains(@class,"language-switcher")]'),rel
 assert not re.search(r'(?:language\.js|languages\.css|arabic\.css|/i18n/)',p.read_text()),rel
 for e in t.xpath('//*[@href or @src or @srcset]'):
  values=[e.get('href'),e.get('src')]
  if e.get('srcset'):values += [x.strip().split()[0] for x in e.get('srcset').split(',')]
  for v in filter(None,values):
   u=urlsplit(urljoin('https://chinaattest.com/'+rel,v))
   if u.scheme not in ['http','https'] or u.netloc!='chinaattest.com':continue
   dest=D/unquote(u.path).lstrip('/');dest=dest/'index.html' if u.path.endswith('/') else dest
   assert dest.is_file(),rel+' -> '+v
   if u.fragment and dest.suffix=='.html':
    target=html.parse(str(dest));assert target.xpath('//*[@id=$id or @name=$id]',id=unquote(u.fragment)),rel+' missing anchor '+v
   refs+=1
for rel,digest in json.loads((S/'asset-baseline.json').read_text()).items():assert hashlib.sha256((D/rel).read_bytes()).hexdigest()==digest,rel
for p in D.rglob('*.css'):
 for v in re.findall(r'url\(\s*[\"\']?([^\)\"\']+)',p.read_text()):
  if v.startswith(('data:','http:','https:','#')):continue
  assert (p.parent/urlsplit(v).path).is_file(),str(p)+' -> '+v
print(f'PASS: {len(expected)} original English paths; unchanged metadata, main text and JSON-LD (WebSite language narrowed to English); {refs} local references and anchors; shared asset hashes and CSS URLs.')
