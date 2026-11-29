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
def demo(slug,l):
  d=D[slug];h,sub,cta,svc,about=d[l];name=d['name'];bg=d['ac'];ac=d['ac'];pg=d['bg']
  lab=[x for x in IND if x[0]==slug][0];indn=t(l,lab[1],lab[2])
  mq=' ★ '.join([name.upper(),t(l,'OPEN TODAY','ABIERTO HOY'),t(l,'FREE QUOTES','COTIZACIÓN GRATIS'),t(l,'BOOK ONLINE','AGENDA EN LÍNEA')])
  cards=''.join(f'<div class="c"><img src="/assets/demos/{slug}/{i%3+1}.jpg" alt="" loading="lazy"><div class="cb"><h3>{E(a)}</h3><p>{E(b)}</p><span class="pr">{E(c)}</span></div></div>' for i,(a,b,c) in enumerate(svc))
  back=t(l,'/industries/','/es/giros/');start=t(l,'/start/','/es/empezar/')
  return f'''<!DOCTYPE html><html lang="{t(l,'en','es')}"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(name)} · {t(l,'Demo website','Página demo')} | Sitelanza</title><meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Lilita+One&family=DM+Sans:wght@400;500;700&display=swap" rel="stylesheet">
<style>
:root{{--pg:{pg};--ac:{ac};--ink:#141414}}*{{box-sizing:border-box;margin:0;padding:0;min-width:0}}
body{{font:17px/1.55 "DM Sans",system-ui,sans-serif;background:var(--pg);color:var(--ink);overflow-x:clip}}img{{display:block;max-width:100%}}a{{color:inherit;text-decoration:none}}
.demo{{background:#111;color:#fff;font-size:14px;padding:9px 16px;display:flex;justify-content:center;gap:14px;flex-wrap:wrap;align-items:center;text-align:center}}.demo a{{background:#fff;color:#111;padding:5px 12px;border-radius:99px;font-weight:700}}
.mq{{background:var(--ink);color:#fff;overflow:hidden;border-block:3px solid var(--ink)}}.mq div{{display:flex;width:max-content;animation:m 28s linear infinite;font:15px "Lilita One";letter-spacing:.06em;padding:8px 0;white-space:nowrap}}.mq span{{padding-right:40px}}@keyframes m{{to{{transform:translateX(-50%)}}}}
nav{{display:flex;justify-content:space-between;align-items:center;padding:18px max(4vw,18px);gap:14px;flex-wrap:wrap}}
.logo{{font:28px "Lilita One";color:var(--ac);background:#fff;border:3px solid var(--ink);border-radius:14px;padding:4px 14px;box-shadow:4px 4px 0 var(--ink);transform:rotate(-2deg)}}
.nl{{display:flex;gap:18px;font-weight:700}}
.b{{display:inline-block;font:20px "Lilita One";letter-spacing:.02em;background:var(--ac);color:#fff;border:3px solid var(--ink);border-radius:14px;padding:12px 22px;box-shadow:5px 5px 0 var(--ink);transition:transform .15s,box-shadow .15s}}.b:hover{{transform:translate(-2px,-2px);box-shadow:7px 7px 0 var(--ink)}}.b.w{{background:#fff;color:var(--ink)}}
.hero{{display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:center;padding:30px max(4vw,18px) 70px;max-width:1240px;margin:auto}}
.tag{{display:inline-block;background:var(--ink);color:#fff;font:14px "Lilita One";letter-spacing:.08em;padding:5px 12px;border-radius:8px;transform:rotate(-1deg);margin-bottom:18px}}
h1{{font:clamp(46px,7vw,92px)/0.95 "Lilita One";color:var(--ac);-webkit-text-stroke:2px var(--ink);text-shadow:5px 5px 0 var(--ink);margin-bottom:20px}}
.sub{{font-size:20px;max-width:480px;margin-bottom:28px}}.cta{{display:flex;gap:14px;flex-wrap:wrap}}
.ph{{border:3px solid var(--ink);border-radius:22px;overflow:hidden;box-shadow:10px 10px 0 var(--ink);transform:rotate(2deg);background:#fff;animation:f 5s ease-in-out infinite}}@keyframes f{{50%{{transform:rotate(1deg) translateY(-8px)}}}}
.ph img{{aspect-ratio:4/3;object-fit:cover;width:100%}}
.sec{{max-width:1240px;margin:auto;padding:60px max(4vw,18px)}}h2{{font:clamp(34px,4.6vw,56px)/1 "Lilita One";margin-bottom:28px}}
.cards{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}}
.c{{background:#fff;border:3px solid var(--ink);border-radius:20px;overflow:hidden;box-shadow:6px 6px 0 var(--ink);transition:transform .2s}}.c:hover{{transform:translateY(-6px) rotate(-1deg)}}
.c img{{aspect-ratio:16/10;object-fit:cover;width:100%;border-bottom:3px solid var(--ink)}}.cb{{padding:18px}}.cb h3{{font:24px "Lilita One";margin-bottom:6px}}.pr{{display:inline-block;margin-top:12px;background:var(--pg);border:2px solid var(--ink);border-radius:99px;padding:4px 12px;font-weight:700}}
.ab{{display:grid;grid-template-columns:1fr 1fr;gap:30px;align-items:center;background:var(--ac);color:#fff;border:3px solid var(--ink);border-radius:26px;box-shadow:8px 8px 0 var(--ink);padding:clamp(24px,4vw,48px)}}.ab h2{{color:#fff;-webkit-text-stroke:1.5px var(--ink)}}.ab img{{border:3px solid var(--ink);border-radius:18px;aspect-ratio:4/3;object-fit:cover}}
.info{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}}.i{{background:#fff;border:3px solid var(--ink);border-radius:18px;padding:20px;box-shadow:5px 5px 0 var(--ink)}}.i b{{font:20px "Lilita One";display:block;margin-bottom:4px}}
footer{{text-align:center;padding:40px 18px 60px;font-weight:500}}
@media(max-width:820px){{.hero,.ab{{grid-template-columns:1fr}}.cards,.info{{grid-template-columns:1fr}}.nl{{display:none}}}}
@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style></head><body>
<div class="demo">{t(l,f'Demo website for {indn.lower()} by Sitelanza. Your site is made with your own photos and information.',f'Página demo para {indn.lower()} hecha por Sitelanza. Tu página se hace con tus fotos e información.')} <a href="{start}">{t(l,'I want one like this','Quiero una así')}</a> <a href="{back}">{t(l,'Back','Volver')}</a></div>
<div class="mq"><div><span>{mq}</span><span>{mq}</span><span>{mq}</span><span>{mq}</span></div></div>
<nav><span class="logo">{E(name)}</span><div class="nl"><a href="#s">{t(l,'Services','Servicios')}</a><a href="#a">{t(l,'About','Nosotros')}</a><a href="#c">{t(l,'Contact','Contacto')}</a></div><a class="b" href="#c">{E(cta)}</a></nav>
<header class="hero"><div><span class="tag">{E(indn.upper())}</span><h1>{E(h)}</h1><p class="sub">{E(sub)}</p><div class="cta"><a class="b" href="#c">{E(cta)}</a><a class="b w" href="#s">{t(l,'See services','Ver servicios')}</a></div></div><div class="ph"><img src="/assets/demos/{slug}/0.jpg" alt=""></div></header>
<section class="sec" id="s"><h2>{t(l,'What we do','Lo que hacemos')}</h2><div class="cards">{cards}</div><p style="margin-top:16px;font-size:14px;opacity:.7">{t(l,'Sample prices for this demo.','Precios de muestra para este demo.')}</p></section>
<section class="sec" id="a"><div class="ab"><div><h2>{t(l,'Why choose us','Por qué elegirnos')}</h2><p style="font-size:19px">{E(about)}</p></div><img src="/assets/demos/{slug}/2.jpg" alt=""></div></section>
<section class="sec" id="c"><h2>{t(l,'Visit or contact us','Visítanos o contáctanos')}</h2><div class="info"><div class="i"><b>{t(l,'Hours','Horario')}</b>{t(l,'Mon to Sat, 9 AM to 7 PM','Lun a sáb, 9:00 a 19:00')}</div><div class="i"><b>WhatsApp</b>{t(l,'Message us any time','Escríbenos a cualquier hora')}</div><div class="i"><b>{t(l,'Location','Ubicación')}</b>{t(l,'Google Maps on your site','Google Maps en tu página')}</div></div><div class="cta" style="margin-top:26px"><a class="b" href="{start}">{t(l,'Get a site like this','Quiero una página así')}</a></div></section>
<footer>{E(name)} · {t(l,'Demo by','Demo por')} <a href="{t(l,'/','/es/')}" style="text-decoration:underline">Sitelanza</a> · <a href="{t(l,'/credits/','/es/creditos/')}" style="text-decoration:underline">{t(l,'Photo credits','Créditos de fotos')}</a></footer>
</body></html>'''
for s,*_ in IND:
  w(f'/demos/{s}/',demo(s,'en'));w(f'/demos/{s}/es/',demo(s,'es'))
print('demos ok')
