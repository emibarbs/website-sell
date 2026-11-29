import os,json,html
OUT='/home/claude/build'
def w(path,s):
  p=OUT+path+('index.html' if path.endswith('/') else '');os.makedirs(os.path.dirname(p),exist_ok=True);open(p,'w').write(s)
E=html.escape
# ---------- data ----------
P={ # pricing
 'es':dict(cur='MXN',sym='$',web='1,999',store='2,999',ship='349',maint='299',exp='599',logo='199',per='/mes',pay='50% de anticipo no reembolsable y 50% a los 3 días, cuando ves el primer avance.'),
 'en':dict(cur='USD',sym='$',web='200',store='250',ship='20',maint='25',exp='30',logo='10',per='/mo',pay='Full payment upfront. Payments are non-refundable.')}
R={ # routes
 'home':('/','/es/'),'work':('/work/','/es/trabajos/'),'web':('/website/','/es/pagina-web/'),'store':('/online-store/','/es/tienda-en-linea/'),
 'pricing':('/pricing/','/es/precios/'),'how':('/how-it-works/','/es/como-funciona/'),'call':('/book-a-call/','/es/agendar-llamada/'),
 'faq':('/faq/','/es/preguntas-frecuentes/'),'domains':('/domains/','/es/dominios/'),'ind':('/industries/','/es/giros/'),'start':('/start/','/es/empezar/'),'credits':('/credits/','/es/creditos/'),'contact':('/contact/','/es/contacto/')}
def r(k,l):return R[k][0 if l=='en' else 1]
IND=[('contractors','Contractors','Contratistas','Quotes, project galleries and service areas.','Cotizaciones, galería de obras y zonas de servicio.'),
('roofers','Roofers','Techos e impermeabilización','Free inspection requests and before and after photos.','Solicitudes de revisión y fotos de antes y después.'),
('landscaping','Landscaping','Jardinería','Seasonal services and easy booking.','Servicios por temporada y agenda fácil.'),
('cleaning','Cleaning','Limpieza','Instant quote form and recurring plans.','Cotización al instante y planes recurrentes.'),
('restaurants','Restaurants','Restaurantes','Menu, reservations and orders.','Menú, reservaciones y pedidos.'),
('foodtrucks','Food trucks','Food trucks','Where to find you today and your menu.','Dónde encontrarte hoy y tu menú.'),
('salons','Salons and spas','Salones y spas','Services, prices and online appointments.','Servicios, precios y citas en línea.'),
('barbers','Barbers','Barberías','Cuts, prices and bookings.','Cortes, precios y citas.'),
('detailing','Auto detailing','Detallado automotriz','Packages and mobile service areas.','Paquetes y servicio a domicilio.'),
('bakeries','Bakeries','Panaderías y pastelerías','Online orders with pickup or delivery.','Pedidos en línea con recoger o envío.'),
('shops','Local shops','Tiendas locales','Catalog, hours and location.','Catálogo, horarios y ubicación.'),
('stores','Online stores','Tiendas en línea','Full ecommerce with admin panel.','Ecommerce completo con panel de admin.')]
WORK=[('Vivlings','https://vivlings.com','vivlings','#d8bf95','Online store','Tienda en línea'),('Vanilla by Allier','https://vanillabyallier.com','vanilla','#fbf8f5','Bakery website','Página de repostería'),
('Lacrilú','https://lacrilu.netlify.app','lacrilu','#fff9f7','Custom invitations studio','Estudio de invitaciones'),('VAELTO','https://vaelto.netlify.app','vaelto','#08090a','Tech product pre-orders','Preventa de producto tecnológico')]
def t(l,en,es):return es if l=='es' else en
# ---------- layout ----------
NAVK=[('work','Work','Trabajos'),('web','Websites','Páginas web'),('store','Online stores','Tiendas en línea'),('pricing','Pricing','Precios'),('how','How it works','Cómo funciona'),('contact','Contact','Contacto')]
def layout(l,key,title,desc,body,extra_head=''):
  alt=r(key,'es' if l=='en' else 'en') if key in R else ('/es/' if l=='en' else '/')
  can='https://sitelanza.com'+(r(key,l) if key in R else '/')
  navl=''.join(f'<a href="{r(k,l)}"{" class=on" if k==key else ""}>{t(l,a,b)}</a>' for k,a,b in NAVK)
  foot_cols=[(t(l,'Services','Servicios'),[('web',t(l,'Websites','Páginas web')),('store',t(l,'Online stores','Tiendas en línea')),('domains',t(l,'Domains','Dominios')),('ind',t(l,'Industries','Giros'))]),
   (t(l,'Company','Sitelanza'),[('work',t(l,'Our work','Trabajos')),('how',t(l,'How it works','Cómo funciona')),('pricing',t(l,'Pricing','Precios')),('faq',t(l,'FAQ','Preguntas frecuentes')),('call',t(l,'Book a call','Agendar llamada')),('credits',t(l,'Photo credits','Créditos de fotos'))])]
  fc=''.join(f'<div><b>{h}</b>'+''.join(f'<a href="{r(k,l)}">{n}</a>' for k,n in ls)+'</div>' for h,ls in foot_cols)
  sup=t(l,'Monday to Saturday<br>9:00 AM to 7:00 PM<br>Central Time (Chicago)','Lunes a sábado<br>9:00 a 19:00<br>Hora del centro de México')
  return f'''<!DOCTYPE html>
<html lang="{t(l,'en-US','es-MX')}" data-theme="light">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{can}">
<link rel="alternate" hreflang="en-us" href="https://sitelanza.com{r(key,'en') if key in R else '/'}">
<link rel="alternate" hreflang="es-mx" href="https://sitelanza.com{r(key,'es') if key in R else '/es/'}">
<link rel="alternate" hreflang="x-default" href="https://sitelanza.com{r(key,'en') if key in R else '/'}">
<meta name="alt-url" content="{alt}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Sitelanza"><meta property="og:locale" content="{t(l,'en_US','es_MX')}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{can}">
<meta property="og:image" content="https://sitelanza.com/assets/og-cover.jpg"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="/favicon.ico?v=3"><link rel="icon" type="image/png" href="/favicon.png?v=3"><link rel="apple-touch-icon" href="/apple-touch-icon.png?v=3">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600;700&family=Instrument+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css">
<script>(function(){{var t=null;try{{t=localStorage.getItem('sl_theme')}}catch(e){{}}if(!t){{try{{t=sessionStorage.getItem('sl_theme')}}catch(e){{}}}}if(!t){{var m=document.cookie.match(/sl_theme=(dark|light)/);if(m)t=m[1]}}if(!t&&window.matchMedia&&matchMedia('(prefers-color-scheme: dark)').matches)t='dark';document.documentElement.dataset.theme=t||'light'}})()</script>
{extra_head}
</head>
<body>
<nav class="top"><div class="wrap">
 <a href="{r('home',l)}" class="brand" aria-label="Sitelanza"><img src="/assets/img/favicon.png" alt="Sitelanza logo" width="34" height="34">Sitelanza</a>
 <div class="links" id="links">{navl}</div>
 <div class="nr"><button class="ib" id="theme" aria-label="{t(l,'Switch color mode','Cambiar modo')}"></button><button class="sib" id="authBtn"></button><a class="btn sm" href="{r('start',l)}" data-start>{t(l,'Start a project','Empezar proyecto')}</a><button class="lang burger" id="burger" aria-label="Menu">Menu</button></div>
</div></nav>
<main>
{body}
</main>
<footer><div class="wrap">
 <p class="flab">Email</p><a class="fbig" href="mailto:sitelanza@sitelanza.com">sitelanza@sitelanza.com</a>
 <div class="fg"><div><b>Sitelanza</b>{t(l,'Web design studio for small businesses.','Estudio de diseño web para negocios.')}<br>© 2026 Sitelanza</div>{fc}<div><b>{t(l,'Support','Soporte')}</b>{sup}</div></div>
</div></footer>
<div class="ov" id="ov"><div class="modal" id="modal"></div></div>
<div class="chat"><div class="cw" id="cw"><header>{t(l,'Chat with us','Escríbenos')}<button aria-label="Close" onclick="toggleChat()">&times;</button></header>
<div id="cgate" class="cgate"><p>{t(l,'Sign in to chat with our team. Support hours: Monday to Saturday, 9:00 AM to 7:00 PM Central Time (Chicago).','Inicia sesión para chatear con nuestro equipo. Horario: lunes a sábado, 9:00 a 19:00 (hora del centro).')}</p><button class="btn" style="width:100%">{t(l,'Sign in to chat','Iniciar sesión para chatear')}</button></div>
<div class="msgs" id="msgs"></div><form id="cf"><input id="chp" name="website" tabindex="-1" autocomplete="off" class="hp" aria-hidden="true"><input id="ci" maxlength="800" placeholder="{t(l,'Type a message','Escribe un mensaje')}" autocomplete="off"><button class="btn sm">{t(l,'Send','Enviar')}</button></form></div>
<button class="cfab" onclick="toggleChat()" aria-label="Chat"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 11.5a8.4 8.4 0 0 1-9 8.4 9 9 0 0 1-3.9-.9L3 20.5l1.5-4.6A8.4 8.4 0 0 1 12 3a8.4 8.4 0 0 1 9 8.5z"/></svg><span>{t(l,'Message us','Escríbenos')}</span></button></div>
{'<a class="wa" href="https://wa.me/5215653855296" target="_blank" rel="noopener" aria-label="WhatsApp"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.4a.5.5 0 0 0 0-.4l-.8-1.9c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 11.9 11.9 0 0 0 4.6 4c1.7.7 2.4.8 3.2.7a2.8 2.8 0 0 0 1.8-1.3 2.3 2.3 0 0 0 .2-1.3c-.1-.1-.3-.2-.5-.3z"/></svg><span>WhatsApp</span></a>' if l=='es' else ''}
<div class="toast" id="toast"></div>
<script src="/assets/site.js"></script>
</body></html>'''
ARR_L='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M15 6l-6 6 6 6"/></svg>'
ARR_R='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 6l6 6-6 6"/></svg>'
def ctl(dots=True):return f'<div class="sctl">{"<div class=dots></div>" if dots else "<span></span>"}<div class="arr"><button class="prev" aria-label="Previous">{ARR_L}</button><button class="next" aria-label="Next">{ARR_R}</button></div></div>'
def head(l,crumbk,crumbt,h1,lede):
  return f'<header class="ph"><div class="wrap"><p class="crumb rv"><a href="{r("home",l)}">Sitelanza</a> / {crumbt}</p><h1 class="rv d1">{h1}</h1><p class="lede rv d2">{lede}</p></div></header>'
def band(l,h,btn_k='start',btn=None):
  btn=btn or t(l,'Start your project','Empezar mi proyecto')
  return f'<section style="padding-top:0"><div class="wrap"><div class="rv" style="background:var(--ink);color:#fff;border-radius:28px;padding:clamp(36px,6vw,80px);display:flex;flex-wrap:wrap;gap:28px;align-items:end;justify-content:space-between"><h2 style="font-size:clamp(24px,2.6vw,36px);max-width:760px">{h}</h2><div class="cta"><a class="btn" href="{r(btn_k,l)}" {"data-start" if btn_k=="start" else ""}>{btn}</a><a class="btn g" style="color:#fff;border-color:#ffffff55" href="{r("call",l)}">{t(l,"Book a call","Agendar llamada")}</a></div></div></div></section>'
json.dump({'P':P,'R':R,'IND':IND,'WORK':WORK},open(OUT+'/data.json','w'))
