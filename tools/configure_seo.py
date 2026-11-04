"""Run after the actual public base URL is known; supports project subpaths."""
from pathlib import Path
from urllib.parse import urlsplit
from xml.sax.saxutils import escape
import re,sys
root=Path(__file__).resolve().parents[1]
if len(sys.argv)!=2: raise SystemExit('Usage: python3 tools/configure_seo.py https://actual-host.example/repository/')
base=sys.argv[1].rstrip('/')+'/'
u=urlsplit(base)
if u.scheme!='https' or not u.netloc or u.query or u.fragment: raise SystemExit('Use the verified HTTPS public URL, without query or fragment.')
urls=[]
for f in root.rglob('*.html'):
 s=f.read_text()
 s=re.sub(r'<link rel="canonical"[^>]*>','',s)
 s=re.sub(r'<meta property="og:url"[^>]*>','',s)
 s=re.sub(r'<meta property="og:image"[^>]*>',f'<meta property="og:image" content="{escape(base)}assets/logo.png">',s)
 relative=str(f.relative_to(root));url=base+(relative[:-10] if relative.endswith('index.html') else relative)
 s=s.replace('</head>',f'<link rel="canonical" href="{escape(url)}"><meta property="og:url" content="{escape(url)}"></head>')
 f.write_text(s)
 if f.name!='404.html':urls.append(url)
(root/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+escape(x)+'</loc></url>' for x in sorted(urls))+'</urlset>\n')
(root/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+base+'sitemap.xml\n')
print('Configured canonical URLs, sitemap and robots for',base)
