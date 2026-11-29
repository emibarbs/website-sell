document.addEventListener('DOMContentLoaded',()=>{
const $=s=>document.querySelector(s),L=SL.LANG,es=L==='es',e=SL.esc;
const C=es?{cur:'MXN',web:1999,store:2999,ship:349,maint:299,exp:599,logo:199}:{cur:'USD',web:200,store:250,ship:20,maint:25,exp:30,logo:10};
const f=n=>'$'+n.toLocaleString(es?'es-MX':'en-US')+' '+C.cur;
const tx=(a,b)=>es?b:a;
const S={plan:'web',ship:false,maint:false,exp:false,logo:false,goals:[],style:'Minimal',meet:true};
const GO=[tx('More calls and quotes','Más llamadas y cotizaciones'),tx('Sell online','Vender en línea'),tx('Online bookings','Citas en línea'),tx('Look professional','Verme profesional'),tx('Show my work','Mostrar mi trabajo'),tx('Show up on Google','Salir en Google')];
const ST=['Minimal',tx('Bold','Llamativo'),tx('Elegant','Elegante'),tx('Dark','Oscuro')];
function days(){const o=[],d=new Date();for(let i=1;o.length<12;i++){const x=new Date(d);x.setDate(d.getDate()+i);if(x.getDay()!==0)o.push(x)}return o}
function slots(){const o=[];for(let h=9;h<19;h++)for(const m of[0,30]){if(h===18&&m===30)continue;o.push(`${String(h).padStart(2,'0')}:${m?'30':'00'}`)}return o}
function render(){
 const u=SL.user,root=$('#app');
 if(!u){root.innerHTML=`<div class="card" style="max-width:560px"><h3>${tx('Create your free account to start','Crea tu cuenta gratis para empezar')}</h3><p>${tx('Your project, progress and messages live in your account.','Tu proyecto, avances y mensajes quedan en tu cuenta.')}</p><div class="cta" style="margin-top:18px"><button class="btn" id="ga">${tx('Create account','Crear cuenta')}</button><button class="btn g" id="gl">${tx('Sign in','Iniciar sesión')}</button></div></div>`;
  $('#ga').onclick=()=>SL.authForm('register','start');$('#gl').onclick=()=>SL.authForm('login','start');return}
 const opt=(n,v,on,b,s,p)=>`<label class="opt ${on?'on':''}"><input type="${n==='plan'?'radio':'checkbox'}" name="${n}" value="${v}" ${on?'checked':''}><div><b>${b}</b><span>${s}</span></div><span class="price">${p}</span></label>`;
 root.innerHTML=`<div class="layout"><div>
 <div class="fs"><h3>${tx('1. Plan','1. Plan')}</h3><div style="display:grid;gap:10px;margin-top:14px">
 ${opt('plan','web',S.plan==='web',tx('Website','Página web'),tx('Up to 7 sections, contact, WhatsApp, Google Maps.','Hasta 7 secciones, contacto, WhatsApp, Google Maps.'),f(C.web))}
 ${opt('plan','store',S.plan==='store',tx('Online store','Tienda en línea'),tx('Cart, payment gateway, login and admin panel.','Carrito, pasarela de pago, login y panel de admin.'),f(C.store))}</div></div>
 <div class="fs"><h3>${tx('2. Extras (optional)','2. Extras (opcionales)')}</h3><div style="display:grid;gap:10px;margin-top:14px">
 ${opt('ship','1',S.ship,tx('Shipping setup','Configuración de envíos'),tx('Zones, rates and carrier recommendations.','Zonas, tarifas y recomendación de paqueterías.'),'+'+f(C.ship))}
 ${opt('maint','1',S.maint,tx('Maintenance and hosting','Mantenimiento y hosting'),tx('Hosting on our server and monthly changes.','Hosting en nuestro servidor y cambios del mes.'),f(C.maint)+tx('/mo','/mes'))}
 ${opt('logo','1',S.logo,tx('Logo design','Te hacemos tu logo'),tx('In the colors you like.','En los colores que te gustan.'),'+'+f(C.logo))}
 ${opt('exp','1',S.exp,tx('Express delivery (48 h)','Entrega exprés (48 h)'),tx('If you send all your information at the start.','Si mandas toda tu información al inicio.'),'+'+f(C.exp))}</div>
 <p class="mut" style="font-size:15px;margin-top:10px">${tx('The domain is quoted separately.','El dominio se cotiza aparte.')} <a class="ul" href="${es?'/es/dominios/':'/domains/'}">${tx('Check prices','Ver precios')}</a></p></div>
 <div class="fs"><h3>${tx('3. Your business','3. Tu negocio')}</h3>
 <div class="two"><div><label>${tx('Business name','Nombre del negocio')}</label><input id="bn"></div><div><label>${tx('Industry','Giro')}</label><input id="bi"></div></div>
 <div class="two"><div><label>${tx('City','Ciudad')}</label><input id="bc"></div><div><label>${tx('Phone (optional)','Teléfono (opcional)')}</label><input id="bp" type="tel"></div></div>
 <label>${tx('What should your site do?','¿Qué debe lograr tu página?')}</label><div class="pills" id="gl2"></div>
 <label>${tx('Style','Estilo')}</label><div class="pills" id="st2"></div>
 <label>${tx('Domain you want (optional)','Dominio que quieres (opcional)')}</label><input id="bd" placeholder="${tx('yourbusiness.com','tunegocio.com')}">
 <label>${tx('Anything else? (optional)','¿Algo más? (opcional)')}</label><textarea id="bx" rows="3"></textarea></div>
 <div class="fs"><h3>${tx('4. Kickoff call on Google Meet','4. Llamada por Google Meet')}</h3><p class="mut" style="font-size:15px">${tx('15 minutes, optional. Central Time.','15 minutos, opcional. Hora del centro.')}</p>
 <div style="display:grid;gap:10px;margin-top:12px"><label class="opt ${S.meet?'on':''}"><input type="radio" name="mt" value="1" ${S.meet?'checked':''}><div><b>${tx('Yes, book a call','Sí, agendar llamada')}</b></div></label><label class="opt ${!S.meet?'on':''}"><input type="radio" name="mt" value="0" ${!S.meet?'checked':''}><div><b>${tx('No, email only','No, solo por correo')}</b></div></label></div>
 <div class="two" id="mw" style="${S.meet?'':'display:none'}"><div><label>${tx('Day','Día')}</label><select id="md">${days().map(d=>`<option value="${d.toISOString().slice(0,10)}">${d.toLocaleDateString(es?'es-MX':'en-US',{weekday:'long',month:'short',day:'numeric'})}</option>`).join('')}</select></div><div><label>${tx('Time','Hora')}</label><select id="mh">${slots().map(s=>`<option>${s}</option>`).join('')}</select></div></div></div>
 </div><aside class="sum"><h3 style="font-size:22px;margin-bottom:8px">${tx('Summary','Resumen')}</h3><div id="sm"></div><div id="fa"></div>
 <button class="btn" style="width:100%;margin-top:16px" id="go">${tx('Send my project','Enviar mi proyecto')}</button>
 <p class="mut" style="font-size:13px;margin-top:12px">${es?'Después te enviamos el enlace para pagar el 50% de anticipo (no reembolsable). El otro 50% se paga a los 3 días al ver tu avance.':'Next, we email you a secure payment link. Payments are non-refundable.'}</p></aside></div>`;
 const pills=(id,arr,multi)=>{const el=$('#'+id);el.innerHTML=arr.map(a=>`<button type="button" class="pl ${(multi?S.goals.includes(a):S.style===a)?'on':''}">${e(a)}</button>`).join('');el.querySelectorAll('.pl').forEach((b,i)=>b.onclick=()=>{const a=arr[i];if(multi)S.goals=S.goals.includes(a)?S.goals.filter(x=>x!==a):[...S.goals,a];else S.style=a;pills(id,arr,multi)})};
 pills('gl2',GO,1);pills('st2',ST,0);
 root.querySelectorAll('input[name=plan],input[name=ship],input[name=maint],input[name=exp],input[name=logo],input[name=mt]').forEach(i=>i.onchange=()=>{
  if(i.name==='plan')S.plan=i.value;else if(i.name==='mt')S.meet=i.value==='1';else S[i.name]=i.checked;
  root.querySelectorAll('.opt input').forEach(x=>x.closest('.opt').classList.toggle('on',x.checked));$('#mw').style.display=S.meet?'':'none';sum()});
 sum();$('#go').onclick=send}
function total(){return (S.plan==='store'?C.store:C.web)+(S.ship?C.ship:0)+(S.exp?C.exp:0)+(S.logo?C.logo:0)}
function sum(){const t=total();$('#sm').innerHTML=`<div class="ln"><span>${S.plan==='store'?tx('Online store','Tienda en línea'):tx('Website','Página web')}</span><b>${f(S.plan==='store'?C.store:C.web)}</b></div>${S.ship?`<div class="ln"><span>${tx('Shipping setup','Envíos')}</span><b>${f(C.ship)}</b></div>`:''}${S.exp?`<div class="ln"><span>${tx('Express','Exprés')}</span><b>${f(C.exp)}</b></div>`:''}${S.logo?`<div class="ln"><span>Logo</span><b>${f(C.logo)}</b></div>`:''}${S.maint?`<div class="ln"><span>${tx('Maintenance','Mantenimiento')}</span><b>${f(C.maint)}${tx('/mo','/mes')}</b></div>`:''}<div class="ln"><span>${tx('Domain','Dominio')}</span><span>${tx('Quoted','Se cotiza')}</span></div><div class="ln t"><span>Total</span><span>${f(t)}</span></div>${es?`<div class="ln"><span>Anticipo 50%</span><b>${f(Math.ceil(t/2))}</b></div>`:''}`}
async function send(){const bn=$('#bn').value.trim();if(!bn){$('#fa').innerHTML=`<div class="alert e">${tx('Please add your business name.','Agrega el nombre de tu negocio.')}</div>`;return}
 const b=$('#go');b.disabled=true;const md=S.meet?$('#md').value:'',mh=S.meet?$('#mh').value:'';
 const det=[`Plan: ${S.plan}`,`Market: ${es?'Mexico (MXN)':'USA (USD)'}`,`Total: ${f(total())}`,S.ship&&'Extra: shipping setup',S.maint&&'Extra: maintenance + hosting',S.exp&&'Extra: express 48h',S.logo&&'Extra: logo design',`Industry: ${$('#bi').value}`,`City: ${$('#bc').value}`,$('#bp').value&&`Phone: ${$('#bp').value}`,S.goals.length&&`Goals: ${S.goals.join(', ')}`,$('#bd').value&&`Domain wanted: ${$('#bd').value}`,$('#bx').value&&`Notes: ${$('#bx').value}`,S.meet&&`Google Meet: ${md} ${mh} (Central Time)`].filter(Boolean).join('\n');
 try{await SL.api('/api/projects/submit',{method:'POST',body:JSON.stringify({customerName:SL.user.name,customerEmail:SL.user.email,packageSlug:S.plan==='store'?'ecommerce-store':'business-website',brandName:bn,designStyle:S.style,domainChoice:$('#bd').value,hostingPlan:S.maint?'managed':'self',wantsMeeting:S.meet,meetingDate:md,meetingTime:mh,details:det})});
  $('#app').innerHTML=`<div class="card" style="max-width:640px"><h3>${tx('We got your project.','Recibimos tu proyecto.')}</h3><p>${es?`Te escribimos a <b>${e(SL.user.email)}</b> con el enlace para pagar el anticipo del 50% (${f(Math.ceil(total()/2))}).`:`We will email <b>${e(SL.user.email)}</b> a secure payment link for ${f(total())}.`} ${S.meet?tx('Your Google Meet invite will arrive by email.','Tu invitación de Google Meet llegará por correo.'):''}</p></div>`}
 catch(err){$('#fa').innerHTML=`<div class="alert e">${e(err.message)}</div>`;b.disabled=false}}
document.addEventListener('sl:boot',render);
});
