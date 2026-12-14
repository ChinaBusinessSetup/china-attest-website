"""Render the Apostille collection from its HTML template and article records."""
from pathlib import Path
from datetime import datetime
from urllib.parse import urlsplit
from lxml import html,etree
import json
from breadcrumb_schema import add_breadcrumb_schema
ROOT=Path(__file__).resolve().parents[1];D=ROOT/'dist';S=ROOT/'scripts'
PAGE='how-to-apostille.html';URL='https://chinaattest.com/'+PAGE

def build_apostille_listing():
 t=html.fromstring((S/'apostille-listing-source.html').read_bytes());container=t.xpath('//*[@id="apostille-articles"]')[0]
 records=json.loads((S/'apostille-articles.json').read_text())['articles'];seen=set()
 for item in records:
  for field in ('title','url','excerpt','image','imageAlt','category','publishedDate','modifiedDate','readingTime'):
   if field not in item:raise ValueError('Missing article field: '+field)
  if item['url'] in seen:raise ValueError('Duplicate Apostille article URL')
  seen.add(item['url'])
  for key in ('url','image'):
   path=item[key];u=urlsplit(path)
   if u.scheme or u.netloc or path.startswith('/') or '..' in Path(u.path).parts or not (D/u.path).is_file():raise ValueError('Invalid local article '+key+': '+path)
  card=etree.SubElement(container,'a',{'class':'apostille-article-card','href':item['url']})
  etree.SubElement(card,'img',{'class':'apostille-card-image','src':item['image'],'alt':item['imageAlt'],'width':'1254','height':'1254','loading':'lazy','decoding':'async'})
  body=etree.SubElement(card,'div',{'class':'apostille-card-body'});etree.SubElement(body,'span',{'class':'blog-category'}).text=item['category'];etree.SubElement(body,'h2').text=item['title'];etree.SubElement(body,'p',{'class':'apostille-card-excerpt'}).text=item['excerpt']
  meta=etree.SubElement(body,'div',{'class':'blog-byline'});when=item['modifiedDate'] or item['publishedDate'];date=datetime.fromisoformat(when).date();etree.SubElement(meta,'time',{'datetime':when}).text='Updated '+str(date.day)+' '+date.strftime('%B %Y')
  if item['readingTime']:etree.SubElement(meta,'span').text=' · '+item['readingTime']
  etree.SubElement(body,'span',{'class':'apostille-read-more'}).text='Read More →'
 collection={'@type':'CollectionPage','@id':URL+'#collection','url':URL,'name':'How to Apply for an Apostille in China','description':'Practical guides to China apostille requirements, document preparation, application procedures and authentication for overseas use.','isPartOf':{'@id':'https://chinaattest.com/#website'},'publisher':{'@id':'https://chinaattest.com/#organization'},'mainEntity':{'@id':URL+'#articles'}}
 items={'@type':'ItemList','@id':URL+'#articles','numberOfItems':len(records),'itemListElement':[{'@type':'ListItem','position':i,'name':r['title'],'url':'https://chinaattest.com/'+r['url']} for i,r in enumerate(records,1)]}
 etree.SubElement(t.find('head'),'script',{'type':'application/ld+json','data-apostille-collection':'v1'}).text=json.dumps({'@context':'https://schema.org','@graph':[collection,items]},ensure_ascii=False).replace('<','\\u003c')
 add_breadcrumb_schema(t,D/PAGE)
 (D/PAGE).write_bytes(html.tostring(t,encoding='utf-8',doctype='<!DOCTYPE html>'))
 print('Apostille listing:',len(records),'article cards generated.')
if __name__=='__main__':build_apostille_listing()
