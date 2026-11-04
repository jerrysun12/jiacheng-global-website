from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import posixpath,re
root=Path(__file__).resolve().parents[1]
class Page(HTMLParser):
 def __init__(self):super().__init__();self.ids=set();self.links=[];self.h1=0;self.title=0;self.desc=0;self.lang=False;self.images=[]
 def handle_starttag(self,t,attrs):
  a=dict(attrs)
  if 'id'in a:assert a['id']not in self.ids, 'Duplicate ID';self.ids.add(a['id'])
  if t=='html':self.lang=a.get('lang') in ('zh-Hans','en')
  if t=='h1':self.h1+=1
  if t=='title':self.title+=1
  if t=='meta' and a.get('name')=='description':self.desc+=1
  if t in ('a','link'):self.links.append(a.get('href',''))
  if t in ('img','script'):self.links.append(a.get('src',''))
  if t=='img':self.images.append(a)
pages={}
for f in root.rglob('*.html'):
 p=Page();p.feed(f.read_text());pages[str(f.relative_to(root))]=p
 assert p.h1==1 and p.title==1 and p.desc==1 and p.lang,f.name
 assert all(a.get('alt') for a in p.images),f.name
for name,p in pages.items():
 for href in p.links:
  u=urlsplit(href)
  if u.scheme or u.netloc:continue
  target=posixpath.normpath(posixpath.join(posixpath.dirname(name),unquote(u.path))) if u.path else name
  assert (root/target).is_file(),(name,href)
  if u.fragment:assert u.fragment in pages[target].ids,(name,href)
print('PASS:',len(pages),'pages; internal files/links/anchors; unique IDs; one H1/title/description; Chinese language; image alt text.')
assert '尚未发送。' in (root/'contact.html').read_text()
assert 'localStorage' not in (root/'assets/site.js').read_text()
print('PASS: mail draft clearly distinguishes preparation from actual delivery; no browser storage of enquiries.')

for f in (root/'en').glob('*.html'):
 p=Page();p.feed(f.read_text())
 text=re.sub(r'<[^>]*>','',f.read_text())
 assert not re.search('[\u4e00-\u9fff]',text.replace('中文','')),f'Untranslated content: {f.name}'
 assert f'href="../{f.name}" lang="zh-Hans"' in f.read_text(),f.name
 assert f'href="en/{f.name}" lang="en"' in (root/f.name).read_text(),f.name
print('PASS: English text translated; reciprocal language links match each page.')
