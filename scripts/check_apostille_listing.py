"""Independent data-driven collection checks used by English and standalone tests."""
from pathlib import Path
from datetime import datetime
from lxml import html,etree
import copy,json
R=Path(__file__).resolve().parents[1];D=R/'dist';S=R/'scripts';PAGE='how-to-apostille.html';URL='https://chinaattest.com/'+PAGE
TITLE='How to Apply for an Apostille in China | China Attest'
DESC='Explore China apostille application guides covering required documents, the application process and preparing Chinese documents for overseas use.'
H1='How to Apply for an Apostille in China'
def validate_apostille_listing():
 t=html.parse(str(D/PAGE));records=json.loads((S/'apostille-articles.json').read_text())['articles'];cards=t.xpath('//*[@id="apostille-articles"]/a');assert len(cards)==len(records)>0
 assert t.xpath('//title/text()')==[TITLE] and t.xpath('//meta[@name="description"]/@content')==[DESC]
 assert t.xpath('//h1/text()')==[H1] and t.xpath('//link[@rel="canonical"]/@href')==[URL]
 assert t.xpath('//meta[@name="robots"]/@content')==['index,follow']
 fields=[('property','og:type','website'),('property','og:title',TITLE),('property','og:description','Explore practical guides to applying for an apostille in China, including document requirements, application procedures and preparing Chinese documents for overseas use.'),('property','og:url',URL),('property','og:image','https://chinaattest.com/assets/china-attest-office.png'),('name','twitter:card','summary_large_image'),('name','twitter:title',TITLE),('name','twitter:description','Explore practical guides to applying for an apostille in China, including document requirements, application procedures and preparing Chinese documents for overseas use.'),('name','twitter:image','https://chinaattest.com/assets/china-attest-office.png')]
 for attr,key,value in fields:assert t.xpath('//meta[@'+attr+'=$key]/@content',key=key)==[value]
 assert len({v['url'] for v in records})==len(records)
 for card,r in zip(cards,records):
  assert card.get('href')==r['url'] and card.get('class')=='apostille-article-card'
  assert (D/r['url']).is_file() and (D/r['image']).is_file()
  assert card.xpath('./img/@src')==[r['image']] and card.xpath('./img/@alt')==[r['imageAlt']]
  assert card.xpath('.//h2/text()')==[r['title']] and card.xpath('.//p[@class="apostille-card-excerpt"]/text()')==[r['excerpt']]
  assert card.xpath('.//span[@class="blog-category"]/text()')==[r['category']]
  when=r['modifiedDate'] or r['publishedDate'];date=datetime.fromisoformat(when).date()
  assert card.xpath('.//time/@datetime')==[when] and card.xpath('.//time/text()')==['Updated '+str(date.day)+' '+date.strftime('%B %Y')]
  assert card.xpath('.//div[@class="blog-byline"]/span/text()')==([' · '+r['readingTime']] if r['readingTime'] else [])
  assert card.xpath('.//span[@class="apostille-read-more"]/text()')==['Read More →']
  assert len(card.xpath('.//*'))==(9 if r['readingTime'] else 8)
  detail=html.parse(str(D/r['url']));article=next(json.loads(x) for x in detail.xpath('//script[@type="application/ld+json"]/text()') if json.loads(x).get('@type') in ['Article','BlogPosting'])
  assert r['title']==article['headline'] and r['publishedDate']==article['datePublished'] and r['modifiedDate']==article['dateModified']
  if r['readingTime']:assert r['readingTime'] in ''.join(detail.getroot().itertext())
 schemas=[json.loads(x) for x in t.xpath('//script[@type="application/ld+json"]/text()')];assert len(schemas)==2
 graph=next(x['@graph'] for x in schemas if '@graph' in x);assert [x['@type'] for x in graph]==['CollectionPage','ItemList'];collection,items=graph
 assert collection=={'@type':'CollectionPage','@id':URL+'#collection','url':URL,'name':H1,'description':'Practical guides to China apostille requirements, document preparation, application procedures and authentication for overseas use.','isPartOf':{'@id':'https://chinaattest.com/#website'},'publisher':{'@id':'https://chinaattest.com/#organization'},'mainEntity':{'@id':URL+'#articles'}}
 assert items=={'@type':'ItemList','@id':URL+'#articles','numberOfItems':len(records),'itemListElement':[{'@type':'ListItem','position':i,'name':r['title'],'url':'https://chinaattest.com/'+r['url']} for i,r in enumerate(records,1)]}
 crumb=next(x for x in schemas if x.get('@type')=='BreadcrumbList');assert [x['name'] for x in crumb['itemListElement']]==['Home','How To','Apostille Guide'];assert [x.get('item') for x in crumb['itemListElement'][:2]]==['https://chinaattest.com/','https://chinaattest.com/blog.html']
 # Everything outside data-owned cards and schemas must match its explicit template.
 actual=html.fromstring((D/PAGE).read_bytes());template=html.fromstring((S/'apostille-listing-source.html').read_bytes())
 for node in actual.xpath('//script[@data-apostille-collection or @data-breadcrumb-schema]'):node.getparent().remove(node)
 box=actual.xpath('//*[@id="apostille-articles"]')[0]
 for child in list(box):box.remove(child)
 assert etree.tostring(actual,method='c14n')==etree.tostring(template,method='c14n'),'Unexpected listing content outside article records'
 return len(records)
if __name__=='__main__':print('PASS: Apostille collection, article records, true dates, card fields, SEO, schemas and template;',validate_apostille_listing(),'cards.')
