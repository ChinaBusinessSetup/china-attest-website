"""Build the existing English guides, breadcrumbs and discovery files."""
from pathlib import Path
from lxml import html
import subprocess,sys
import json
from lxml import etree
from build_guides import prepare,build
from breadcrumb_schema import add_breadcrumb_schema
from entity_schema import add_entity_schema
from review_policy import apply_review_policy,patch_review_redirects
from build_discovery import build_discovery_files
from build_apostille_listing import build_apostille_listing
ROOT=Path(__file__).resolve().parents[1];D=ROOT/'dist';S=ROOT/'scripts'

def page_equivalent(left, right):
 def normalized(raw):
  tree=html.fromstring(raw)
  head=tree.find('head');owned=[]
  for node in list(head):
   if node.get('data-breadcrumb-schema') or node.get('data-entity-schema'):
    owned.append((tuple(sorted(node.attrib.items())),json.dumps(json.loads(node.text),sort_keys=True)))
    head.remove(node)
  # Head-only formatting and generated script position have no rendering effect.
  if head.text is not None and not head.text.strip():head.text=None
  for node in head:
   if node.tail is not None and not node.tail.strip():node.tail=None
  return etree.tostring(tree,method='c14n'),sorted(owned)
 return normalized(left)==normalized(right)

original_html={p:p.read_bytes() for p in D.rglob('*.html')}
build_apostille_listing()

for source in S.glob('*-guide-source.html'):
 city=source.name.removesuffix('-guide-source.html')
 (D/(city+'-police-clearance-certificate-for-foreigners.html')).write_bytes(source.read_bytes())
prepare()
for p in sorted(D.rglob('*.html')):
 t=html.fromstring(p.read_bytes())
 if t.xpath('//meta[translate(@http-equiv,"ABCDEFGHIJKLMNOPQRSTUVWXYZ","abcdefghijklmnopqrstuvwxyz")="refresh"]'):continue
 add_breadcrumb_schema(t,p);add_entity_schema(t,p);apply_review_policy(t,p)
 p.write_bytes(html.tostring(t,encoding='utf-8',doctype='<!DOCTYPE html>'))
# The guide builder reads its checked-in source; enrich that in memory via a temporary source copy.
source=S/'guides-source.html';original=source.read_bytes()
try:
 source.write_bytes((D/'blog.html').read_bytes());build()
finally:source.write_bytes(original)
patch_review_redirects();build_discovery_files()
# Keep existing pages byte-identical when generation made no semantic change.
for page,original_bytes in original_html.items():
 if page.is_file() and page_equivalent(original_bytes,page.read_bytes()):
  if page.read_bytes()!=original_bytes:page.write_bytes(original_bytes)
subprocess.run([sys.executable,str(S/'check-english.py')],check=True)

# Preserve the migration contract and original body DOM on every normal build.
subprocess.run([sys.executable,str(S/"check-city-migration.py")],check=True)
