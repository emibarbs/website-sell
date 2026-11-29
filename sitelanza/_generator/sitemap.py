from gen import *
urls=[]
for k,(en,es) in R.items():
  if k in('start',):continue
  urls+= [en,es]
x='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>https://sitelanza.com{u}</loc></url>\n' for u in urls)+'</urlset>\n'
open(OUT+'/sitemap.xml','w').write(x);open(OUT+'/robots.txt','w').write('User-agent: *\nAllow: /\nDisallow: /api/\nDisallow: /start/\nDisallow: /es/empezar/\n\nSitemap: https://sitelanza.com/sitemap.xml\n')
