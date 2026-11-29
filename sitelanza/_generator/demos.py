from gen import *
D={
'contractors':dict(name='Summit Builders',bg='#f4e3c1',ac='#e4572e',
 en=('Built right. Built on time.','Remodels, additions and repairs for your home.','Get a free quote',[('Kitchen remodels','From design to final touch.','From $8,500'),('Room additions','More space for your family.','From $25,000'),('Repairs','Drywall, doors, floors and more.','From $150')],'Licensed crew, clear quotes and clean job sites.'),
 es=('Bien hecho. A tiempo.','Remodelaciones, ampliaciones y reparaciones para tu casa.','Cotizar gratis',[('Remodelación de cocina','Del diseño al último detalle.','Desde $85,000'),('Ampliaciones','Más espacio para tu familia.','Desde $250,000'),('Reparaciones','Muros, puertas, pisos y más.','Desde $1,500')],'Equipo con experiencia, cotizaciones claras y obras limpias.')),
'roofers':dict(name='TopShield Roofing',bg='#dfe8f1',ac='#1d4ed8',
 en=('Your roof, fixed for good.','Repairs, replacements and free inspections.','Book a free inspection',[('Roof repair','Leaks fixed fast.','From $350'),('Full replacement','New shingles, new warranty.','From $7,900'),('Gutters','Install and cleaning.','From $199')],'Same-week inspections and before and after photos of every job.'),
 es=('Tu techo, bien arreglado.','Impermeabilización, reparaciones y revisión gratis.','Agendar revisión gratis',[('Impermeabilización','Adiós goteras.','Desde $95 m²'),('Reparación de techo','Grietas y filtraciones.','Desde $1,800'),('Canaletas','Instalación y limpieza.','Desde $900')],'Revisión en la misma semana y fotos de antes y después de cada trabajo.')),
'landscaping':dict(name='Green Patch Co.',bg='#e3efd9',ac='#2f7d32',
 en=('A yard you will love.','Lawn care, gardens and seasonal cleanups.','Get a quote',[('Weekly mowing','Always fresh and trimmed.','From $45'),('Garden design','Plants that fit your space.','From $600'),('Cleanups','Leaves, branches and more.','From $150')],'Reliable crews and easy online booking.'),
 es=('Un jardín que te encante.','Pasto, jardines y limpiezas por temporada.','Cotizar',[('Corte de pasto','Siempre parejo y limpio.','Desde $450'),('Diseño de jardín','Plantas para tu espacio.','Desde $6,000'),('Limpieza','Hojas, ramas y más.','Desde $1,500')],'Equipo puntual y agenda en línea fácil.')),
'cleaning':dict(name='Sparkle House',bg='#e6f4f6',ac='#0e7490',
 en=('A clean home, without the work.','House and office cleaning you can count on.','Get an instant quote',[('Standard clean','Every room, top to bottom.','From $120'),('Deep clean','Kitchens, baths and details.','From $220'),('Move in or out','Ready for the next chapter.','From $260')],'Trusted cleaners and recurring plans.'),
 es=('Tu casa limpia, sin esfuerzo.','Limpieza de casas y oficinas de confianza.','Cotizar al instante',[('Limpieza general','Todas las áreas.','Desde $700'),('Limpieza profunda','Cocina, baños y detalles.','Desde $1,300'),('Mudanza','Lista para estrenar.','Desde $1,600')],'Personal de confianza y planes recurrentes.')),
'restaurants':dict(name='La Mesa',bg='#f6e2d3',ac='#b4232a',
 en=('Food worth coming back for.','Fresh dishes, cozy tables and takeout.','Reserve a table',[('Lunch menu','Mon to Fri, 1 to 5 PM.','$15'),('Dinner','Chef specials every night.','From $22'),('Catering','For events and offices.','Quote')],'Order online or book your table in seconds.'),
 es=('Comida para volver.','Platillos frescos, mesas acogedoras y para llevar.','Reservar mesa',[('Comida corrida','Lun a vie, 13 a 17 h.','$180'),('Cena','Especiales del chef.','Desde $250'),('Banquetes','Eventos y oficinas.','Cotizar')],'Ordena en línea o reserva tu mesa en segundos.')),
'foodtrucks':dict(name='Taco Wheels',bg='#fbe7a1',ac='#d9480f',
 en=('Find us. Eat well.','Street tacos on wheels, all over town.','See today’s location',[('Street tacos','Corn tortillas, fresh salsa.','$3.50'),('Burritos','Big and loaded.','$11'),('Events','Book the truck.','Quote')],'Our location updates every day, right on the site.'),
 es=('Encuéntranos. Come rico.','Tacos al pastor sobre ruedas en toda la ciudad.','Ver ubicación de hoy',[('Tacos','Tortilla de maíz y salsa fresca.','$22'),('Gringas','Con queso y piña.','$45'),('Eventos','Renta el food truck.','Cotizar')],'Nuestra ubicación se actualiza cada día en la página.')),
'salons':dict(name='Bloom Studio',bg='#f6e1e7',ac='#be185d',
 en=('Feel like you.','Hair, nails and spa treatments.','Book an appointment',[('Cut and style','With wash and finish.','From $45'),('Color','Highlights and balayage.','From $120'),('Massage','60 relaxing minutes.','$90')],'Book online any time and get a reminder.'),
 es=('Siéntete tú.','Cabello, uñas y tratamientos de spa.','Agendar cita',[('Corte y peinado','Con lavado.','Desde $350'),('Color','Mechas y balayage.','Desde $1,200'),('Masaje','60 minutos de relajación.','$700')],'Agenda en línea a cualquier hora y recibe recordatorio.')),
'barbers':dict(name='Sharp Line',bg='#e7e2da',ac='#111111',
 en=('Fresh cuts. No waiting.','Classic and modern barbering.','Book your chair',[('Haircut','Fade, taper or classic.','$30'),('Beard trim','Shape and hot towel.','$20'),('Cut and beard','The full service.','$45')],'Pick your barber and time online.'),
 es=('Cortes frescos. Sin esperar.','Barbería clásica y moderna.','Apartar mi lugar',[('Corte','Fade, desvanecido o clásico.','$180'),('Barba','Perfilado y toalla caliente.','$120'),('Corte y barba','El servicio completo.','$260')],'Elige tu barbero y tu hora en línea.')),
'detailing':dict(name='Mirror Finish',bg='#dde3ea',ac='#0f766e',
 en=('Like new. Every time.','Mobile car detailing at your door.','Book a detail',[('Express wash','Outside and windows.','$49'),('Full detail','Inside and out.','$189'),('Ceramic coating','Long-lasting shine.','From $499')],'We come to your home or office.'),
 es=('Como nuevo. Siempre.','Lavado y detallado a domicilio.','Agendar servicio',[('Lavado exprés','Exterior y vidrios.','$250'),('Detallado completo','Interior y exterior.','$1,200'),('Cerámico','Brillo duradero.','Desde $3,500')],'Vamos a tu casa u oficina.')),
'bakeries':dict(name='Golden Crumb',bg='#f7e7cf',ac='#a1580f',
 en=('Baked fresh this morning.','Breads, pastries and custom cakes.','Order online',[('Sourdough','Slow fermented.','$9'),('Pastries','Croissants and more.','From $4'),('Custom cakes','For every celebration.','From $45')],'Order online and pick up or get it delivered.'),
 es=('Recién horneado.','Pan, postres y pasteles personalizados.','Pedir en línea',[('Pan de masa madre','Fermentación lenta.','$120'),('Pan dulce','Conchas, cuernitos y más.','Desde $18'),('Pasteles','Para cada celebración.','Desde $450')],'Pide en línea y recoge o recibe a domicilio.')),
'shops':dict(name='Corner & Co.',bg='#ece6db',ac='#7c3aed',
 en=('Your favorite local shop.','Gifts, home goods and local finds.','See the catalog',[('Gifts','Something for everyone.','From $12'),('Home','Decor and essentials.','From $18'),('Local makers','Made in town.','From $10')],'Check our catalog, hours and directions before you visit.'),
 es=('Tu tienda de confianza.','Regalos, artículos para el hogar y productos locales.','Ver catálogo',[('Regalos','Algo para cada quien.','Desde $150'),('Hogar','Decoración y básicos.','Desde $200'),('Hecho aquí','Productos locales.','Desde $120')],'Revisa nuestro catálogo, horarios y cómo llegar.')),
'stores':dict(name='Nova Goods',bg='#e4e6fb',ac='#4338ca',
 en=('Shop online. Delivered fast.','Our products, straight to your door.','Shop now',[('New arrivals','Fresh every week.','From $19'),('Best sellers','Customer favorites.','From $25'),('Gift cards','The easy gift.','From $20')],'Secure checkout, order tracking and your own account.'),
 es=('Compra en línea. Llega rápido.','Nuestros productos directo a tu puerta.','Comprar ahora',[('Novedades','Nuevos cada semana.','Desde $199'),('Más vendidos','Los favoritos.','Desde $249'),('Tarjetas de regalo','El regalo fácil.','Desde $200')],'Pago seguro, rastreo de pedidos y tu propia cuenta.'))}
ST={ # display font, body font, bg, ink, accent, soft
'contractors':('Archivo','Inter','#ffffff','#14202e','#ea580c','#f4f1ec'),
'roofers':('Archivo','Inter','#ffffff','#0f1c2e','#2563eb','#eef2f7'),
'landscaping':('Fraunces','Inter','#fbfaf6','#1c2b1e','#3f7d3a','#eef3e8'),
'cleaning':('Manrope','Manrope','#ffffff','#0f2a33','#0891b2','#ecf7f9'),
'restaurants':('Playfair Display','Inter','#fbf8f3','#231815','#a8322d','#f3ece3'),
'foodtrucks':('Archivo','Inter','#fffaf0','#1f1a14','#e8590c','#fbefd9'),
'salons':('Cormorant Garamond','Inter','#fdfaf8','#2a1f22','#b0476b','#f6ece9'),
'barbers':('Oswald','Inter','#f7f5f2','#151515','#b08d57','#ebe6df'),
'detailing':('Oswald','Inter','#ffffff','#0b1220','#0ea5a4','#eef3f6'),
'bakeries':('Fraunces','Inter','#fdf9f3','#2b1d12','#b86b1f','#f6ecdc'),
'shops':('DM Serif Display','DM Sans','#fbfaf7','#1f1d1a','#6d4bd1','#f1eee8'),
'stores':('Manrope','Manrope','#ffffff','#111827','#4f46e5','#f3f4f8')}
def demo(slug,l):
  d=D[slug];h,sub,cta,svc,about=d[l];name=d['name'];fd,fb,bg,ink,ac,soft=ST[slug]
  lab=[x for x in IND if x[0]==slug][0];indn=t(l,lab[1],lab[2])
  fq='family='+fd.replace(' ','+')+':wght@500;600;700'+('&family='+fb.replace(' ','+')+':wght@400;500;600' if fb!=fd else '')
  cards=''.join(f'<article class="c rv"><div class="ci"><img src="/assets/demos/{slug}/{i+1}.jpg" alt="" loading="lazy"></div><div class="cb"><h3>{E(a)}</h3><p>{E(b2)}</p><div class="cf"><span class="pr">{E(c)}</span><a href="#c">{E(cta)}</a></div></div></article>' for i,(a,b2,c) in enumerate(svc))
  back=t(l,'/industries/','/es/giros/');start=t(l,'/start/','/es/empezar/')
  pts=[t(l,'Fast replies','Respuesta rápida'),t(l,'Clear prices','Precios claros'),t(l,'Book online','Agenda en línea')]
  mq=''.join(f'<span>{x}</span>' for x in [name,t(l,'Open today','Abierto hoy'),t(l,'Free quotes','Cotización gratis'),t(l,'Book online','Agenda en línea')]*3)
  return f'''<!DOCTYPE html><html lang="{t(l,'en','es')}"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(name)} · {t(l,'Demo website','Página demo')} | Sitelanza</title><meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{fq}&display=swap" rel="stylesheet">
<style>
:root{{--bg:{bg};--ink:{ink};--ac:{ac};--soft:{soft};--mut:color-mix(in srgb,var(--ink) 62%,transparent)}}
*{{box-sizing:border-box;margin:0;padding:0;min-width:0}}html{{scroll-behavior:smooth;overflow-x:hidden}}
body{{font:17px/1.6 "{fb}",system-ui,sans-serif;background:var(--bg);color:var(--ink);overflow-x:hidden}}img{{display:block;max-width:100%}}a{{color:inherit;text-decoration:none}}
h1,h2,h3{{font-family:"{fd}",serif;font-weight:600;line-height:1.05;letter-spacing:-.01em}}
.w{{max-width:1200px;margin:auto;padding:0 max(4vw,20px)}}
.demo{{background:#111;color:#fff;font:14px/1.4 system-ui,sans-serif;padding:9px 16px;display:flex;justify-content:center;gap:12px;flex-wrap:wrap;align-items:center;text-align:center}}.demo a{{background:#fff;color:#111;padding:4px 12px;border-radius:99px;font-weight:600}}
.mq{{background:var(--ac);color:#fff;overflow:hidden;max-width:100vw}}.mq div{{display:flex;width:max-content;animation:m 30s linear infinite;font-size:13px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;padding:9px 0}}.mq span{{padding:0 28px;white-space:nowrap}}@keyframes m{{to{{transform:translateX(-50%)}}}}
nav{{position:sticky;top:0;z-index:9;background:color-mix(in srgb,var(--bg) 92%,transparent);backdrop-filter:blur(10px);border-bottom:1px solid color-mix(in srgb,var(--ink) 10%,transparent)}}
nav .w{{display:flex;justify-content:space-between;align-items:center;height:70px;gap:16px}}
.logo{{font:600 24px "{fd}",serif;white-space:nowrap}}.logo i{{color:var(--ac);font-style:normal}}
.nl{{display:flex;gap:26px;font-weight:500}}.nl a:hover{{color:var(--ac)}}
.b{{display:inline-flex;align-items:center;justify-content:center;background:var(--ac);color:#fff;border-radius:10px;padding:13px 22px;font-weight:600;white-space:nowrap;transition:transform .2s,box-shadow .2s;box-shadow:0 10px 24px -12px var(--ac)}}.b:hover{{transform:translateY(-2px)}}
.b.o{{background:transparent;color:#fff;border:1px solid #ffffff80;box-shadow:none}}
.hero{{position:relative;min-height:min(86vh,760px);display:flex;align-items:flex-end;color:#fff;overflow:hidden}}
.hero img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transform:scale(1.06);animation:z 14s ease-out forwards}}@keyframes z{{to{{transform:scale(1)}}}}
.hero:after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,#0000 20%,#000000b3 85%)}}
.hero .w{{position:relative;z-index:1;padding-bottom:clamp(40px,7vw,90px);width:100%}}
.tag{{display:inline-block;font-size:13px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;background:#ffffff26;backdrop-filter:blur(6px);padding:7px 14px;border-radius:99px;margin-bottom:20px}}
.hero h1{{font-size:clamp(44px,7vw,96px);max-width:900px;margin-bottom:18px}}.hero p{{font-size:clamp(18px,1.6vw,21px);max-width:560px;opacity:.92;margin-bottom:28px}}
.cta{{display:flex;gap:12px;flex-wrap:wrap}}
.pts{{display:flex;gap:10px;flex-wrap:wrap;margin-top:30px}}.pts span{{font-size:14px;padding:8px 14px;border-radius:99px;background:#ffffff1f;border:1px solid #ffffff33}}
section{{padding:clamp(64px,8vw,110px) 0}}.soft{{background:var(--soft)}}
.k{{color:var(--ac);font-weight:600;font-size:14px;letter-spacing:.12em;text-transform:uppercase;display:block;margin-bottom:12px}}
h2{{font-size:clamp(34px,4.4vw,56px);margin-bottom:40px;max-width:720px}}
.cards{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}}
.c{{background:#fff;border-radius:16px;overflow:hidden;box-shadow:0 1px 0 #0000000d,0 20px 40px -28px #0006;transition:transform .3s}}.c:hover{{transform:translateY(-6px)}}
.ci{{aspect-ratio:4/3;overflow:hidden}}.ci img{{width:100%;height:100%;object-fit:cover;transition:transform .6s}}.c:hover .ci img{{transform:scale(1.06)}}
.cb{{padding:22px}}.cb h3{{font-size:24px;margin-bottom:6px}}.cb p{{color:var(--mut)}}
.cf{{display:flex;justify-content:space-between;align-items:center;margin-top:18px;gap:10px}}.pr{{font-weight:700;color:var(--ac)}}.cf a{{font-weight:600;font-size:15px;border-bottom:1px solid currentColor}}
.ab{{display:grid;grid-template-columns:1fr 1fr;gap:clamp(28px,5vw,72px);align-items:center}}.ab img{{border-radius:18px;aspect-ratio:4/5;object-fit:cover;width:100%}}
.ab p{{font-size:19px;color:var(--mut);margin-bottom:22px}}.ab ul{{list-style:none;display:grid;gap:12px}}.ab li{{display:flex;gap:12px;align-items:center;font-weight:600}}.ab li:before{{content:"";width:10px;height:10px;border-radius:50%;background:var(--ac);flex:none}}
.gal{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}}.gal img{{border-radius:14px;width:100%;object-fit:cover;aspect-ratio:3/4;transition:transform .5s}}.gal img:hover{{transform:scale(1.03)}}
.info{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}}.i{{background:#fff;border-radius:14px;padding:24px;box-shadow:0 20px 40px -30px #0005}}.i b{{display:block;font-family:"{fd}",serif;font-size:22px;margin-bottom:4px}}.i span{{color:var(--mut)}}
.band{{background:var(--ink);color:#fff;border-radius:22px;padding:clamp(32px,5vw,64px);display:flex;justify-content:space-between;align-items:center;gap:24px;flex-wrap:wrap;margin-top:40px}}.band h3{{font-size:clamp(28px,3.4vw,42px);max-width:640px}}
footer{{padding:40px 20px 56px;text-align:center;color:var(--mut);font-size:15px}}footer a{{text-decoration:underline}}
.rv{{opacity:0;transform:translateY(24px);transition:opacity .7s,transform .7s}}.rv.in{{opacity:1;transform:none}}
@media(max-width:860px){{.cards,.info{{grid-template-columns:1fr}}.ab{{grid-template-columns:1fr}}.nl{{display:none}}.gal{{grid-template-columns:1fr 1fr}}}}
@media(prefers-reduced-motion:reduce){{*{{animation:none!important;transition:none!important}}.rv{{opacity:1;transform:none}}}}
</style></head><body>
<div class="demo">{t(l,f'Demo website for {indn.lower()} by Sitelanza. Your site is made with your own photos and information.',f'Página demo para {indn.lower()} hecha por Sitelanza. Tu página se hace con tus fotos e información.')} <a href="{start}">{t(l,'I want one like this','Quiero una así')}</a> <a href="{back}">{t(l,'Back','Volver')}</a></div>
<div class="mq"><div>{mq}{mq}</div></div>
<nav><div class="w"><span class="logo">{E(name.split()[0])}<i> {E(" ".join(name.split()[1:]))}</i></span><div class="nl"><a href="#s">{t(l,'Services','Servicios')}</a><a href="#a">{t(l,'About','Nosotros')}</a><a href="#g">{t(l,'Gallery','Galería')}</a><a href="#c">{t(l,'Contact','Contacto')}</a></div><a class="b" href="#c">{E(cta)}</a></div></nav>
<header class="hero"><img src="/assets/demos/{slug}/0.jpg" alt=""><div class="w"><span class="tag">{E(indn)}</span><h1>{E(h)}</h1><p>{E(sub)}</p><div class="cta"><a class="b" href="#c">{E(cta)}</a><a class="b o" href="#s">{t(l,'See services','Ver servicios')}</a></div><div class="pts">{''.join(f'<span>{x}</span>' for x in pts)}</div></div></header>
<section id="s"><div class="w"><span class="k">{t(l,'Services','Servicios')}</span><h2>{t(l,'What we do','Lo que hacemos')}</h2><div class="cards">{cards}</div><p style="margin-top:18px;font-size:14px;color:var(--mut)">{t(l,'Sample prices for this demo.','Precios de muestra para este demo.')}</p></div></section>
<section id="a" class="soft"><div class="w ab"><img class="rv" src="/assets/demos/{slug}/3.jpg" alt="" loading="lazy"><div class="rv"><span class="k">{t(l,'About us','Nosotros')}</span><h2 style="margin-bottom:18px">{t(l,'Why customers choose us','Por qué nos eligen')}</h2><p>{E(about)}</p><ul>{''.join(f'<li>{x}</li>' for x in pts)}</ul></div></div></section>
<section id="g"><div class="w"><span class="k">{t(l,'Gallery','Galería')}</span><h2>{t(l,'Our work','Nuestro trabajo')}</h2><div class="gal rv">{''.join(f'<img src="/assets/demos/{slug}/{i}.jpg" alt="" loading="lazy">' for i in range(4))}</div></div></section>
<section id="c" class="soft"><div class="w"><span class="k">{t(l,'Contact','Contacto')}</span><h2>{t(l,'Visit or contact us','Visítanos o contáctanos')}</h2><div class="info"><div class="i rv"><b>{t(l,'Hours','Horario')}</b><span>{t(l,'Mon to Sat, 9 AM to 7 PM','Lun a sáb, 9:00 a 19:00')}</span></div><div class="i rv"><b>WhatsApp</b><span>{t(l,'Message us any time','Escríbenos a cualquier hora')}</span></div><div class="i rv"><b>{t(l,'Location','Ubicación')}</b><span>{t(l,'Google Maps on your site','Google Maps en tu página')}</span></div></div>
<div class="band rv"><h3>{t(l,'Want a website like this for your business?','¿Quieres una página así para tu negocio?')}</h3><a class="b" href="{start}">{t(l,'Get started with Sitelanza','Empezar con Sitelanza')}</a></div></div></section>
<footer>{E(name)} · {t(l,'Demo by','Demo por')} <a href="{t(l,'/','/es/')}">Sitelanza</a> · <a href="{t(l,'/credits/','/es/creditos/')}">{t(l,'Photo credits','Créditos de fotos')}</a></footer>
<script>{{const io=new IntersectionObserver(es=>es.forEach(e=>{{if(e.isIntersecting){{e.target.classList.add('in');io.unobserve(e.target)}}}}),{{threshold:.12}});document.querySelectorAll('.rv').forEach(x=>io.observe(x))}}</script>
</body></html>'''
for s,*_ in IND:
  w(f'/demos/{s}/',demo(s,'en'));w(f'/demos/{s}/es/',demo(s,'es'))
print('demos ok')
