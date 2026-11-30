{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const LANG=document.documentElement.lang.startsWith('es')?'es':'en';
const ALT=document.querySelector('meta[name="alt-url"]')?.content||(LANG==='es'?'/':'/es/');
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const T={
en:{signin:'Sign in',account:'My account',welcome:'Welcome back',create:'Create your account',sub1:'Sign in to continue with your project.',sub2:'Start your project in minutes.',tc:'Create account',ts:'Sign in',name:'Full name',email:'Email',pass:'Password',g:'Continue with Google',or:'or with email',retry:'Please try again.',chatT:'Chat with us',gate:'Sign in to chat with our team. Support hours: Monday to Saturday, 9:00 AM to 7:00 PM Central Time (Chicago).',gateB:'Sign in to chat',type:'Type a message',send:'Send',hi:'Hi! How can we help with your website or online store?',fast:'You are sending messages too fast.',many:'Too many messages. Please wait a minute or email us.',links:'Links are limited in chat. Please email us instead.',spam:'Message looks like spam.',wait:'Please wait a moment before sending.',viewMX:'View Mexico site',viewUS:'View US site',gerr:'Could not complete Google sign-in. Please try again.',signed:'Signed in as '},
es:{signin:'Iniciar sesión',account:'Mi cuenta',welcome:'Bienvenido de nuevo',create:'Crea tu cuenta',sub1:'Inicia sesión para continuar con tu proyecto.',sub2:'Empieza tu proyecto en minutos.',tc:'Crear cuenta',ts:'Iniciar sesión',name:'Nombre completo',email:'Correo',pass:'Contraseña',g:'Continuar con Google',or:'o con tu correo',retry:'Intenta de nuevo.',chatT:'Escríbenos',gate:'Inicia sesión para chatear con nuestro equipo. Horario: lunes a sábado, 9:00 a 19:00 (hora del centro).',gateB:'Iniciar sesión para chatear',type:'Escribe un mensaje',send:'Enviar',hi:'¡Hola! ¿En qué te ayudamos con tu página o tienda en línea?',fast:'Estás enviando mensajes muy rápido.',many:'Demasiados mensajes. Espera un minuto o escríbenos por correo.',links:'Los enlaces están limitados en el chat. Mejor escríbenos por correo.',spam:'El mensaje parece spam.',wait:'Espera un momento antes de enviar.',viewMX:'Ver sitio México',viewUS:'Ver sitio USA',gerr:'No se pudo iniciar sesión con Google. Intenta de nuevo.',signed:'Sesión iniciada como '}}[LANG];
window.SL={LANG,T,esc,api,toast,user:null,authForm,startHref:document.querySelector('a[data-start]')?.href||(LANG==='es'?'/es/empezar/':'/start/')};
async function api(url,opt={}){const r=await fetch(url,{credentials:'include',headers:{'Content-Type':'application/json'},...opt});let d={};try{d=await r.json()}catch(e){}if(!r.ok||d.ok===false)throw new Error(d.error||d.message||(LANG==='es'?'Algo salió mal. Intenta de nuevo.':'Something went wrong. Please try again.'));return d}
function toast(t){const e=$('#toast');if(!e)return;e.textContent=t;e.style.display='block';clearTimeout(e._t);e._t=setTimeout(()=>e.style.display='none',3800)}

/* geo: Mexico gets /es/ in MXN, every other country gets the US site in USD. Admins can override. */
(async()=>{let view=null;try{view=localStorage.getItem('sl_view')}catch(e){}
 let want=view;
 if(!want){try{const t=await fetch('/cdn-cgi/trace').then(r=>r.ok?r.text():'');const m=t.match(/loc=([A-Z]{2})/);if(m)want=m[1]==='MX'?'es':'en'}catch(e){}}
 if(want&&want!==LANG&&/sitelanza\.com$/.test(location.hostname))location.replace(ALT)})();

/* theme */
const SUN='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.5v2M12 19.5v2M4.6 4.6l1.4 1.4M18 18l1.4 1.4M2.5 12h2M19.5 12h2M4.6 19.4L6 18M18 6l1.4-1.4"/></svg>',MOON='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M20.5 14.2A8.5 8.5 0 0 1 9.8 3.5a8.5 8.5 0 1 0 10.7 10.7z"/></svg>',USER='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.4 3.6-7 8-7s8 2.6 8 7"/></svg>';
function setTheme(t,save){document.documentElement.dataset.theme=t;const b=$('#theme');if(b)b.innerHTML=t==='dark'?SUN:MOON;if(save){try{localStorage.setItem('sl_theme',t)}catch(e){}try{sessionStorage.setItem('sl_theme',t)}catch(e){}try{document.cookie='sl_theme='+t+';path=/;max-age=31536000;SameSite=Lax'}catch(e){}}}
setTheme(document.documentElement.dataset.theme||'light');
$('#theme')&&($('#theme').onclick=()=>setTheme(document.documentElement.dataset.theme==='dark'?'light':'dark',1));
$('#burger')&&($('#burger').onclick=()=>$('#links').classList.toggle('on'));

/* reveal on scroll */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12});
$$('.rv').forEach(el=>io.observe(el));

/* rotating word */
$$('[data-words]').forEach(el=>{const w=el.dataset.words.split('|');let i=0;setInterval(()=>{el.classList.add('out');setTimeout(()=>{i=(i+1)%w.length;el.textContent=w[i];el.classList.remove('out')},350)},2600)});

/* sliders */
$$('.slider').forEach(sl=>{const tr=sl.querySelector('.track'),ss=[...tr.children],dots=sl.querySelector('.dots'),auto=+sl.dataset.auto||0;let cur=0,tm=null;
 if(dots)dots.innerHTML=ss.map((_,i)=>`<button aria-label="Slide ${i+1}"></button>`).join('');
 const setOn=i=>{dots&&[...dots.children].forEach((d,j)=>d.classList.toggle('on',j===i));sl.querySelectorAll('[data-for]').forEach(x=>x.classList.toggle('on',+x.dataset.for===i))};
 const go=i=>{cur=(i+ss.length)%ss.length;setOn(cur);tr.scrollTo({left:ss[cur].offsetLeft-tr.offsetLeft,behavior:'smooth'})};
 const mark=()=>{const i=Math.round(tr.scrollLeft/tr.clientWidth);cur=i;dots&&[...dots.children].forEach((d,j)=>d.classList.toggle('on',j===i));sl.querySelectorAll('[data-for]').forEach(x=>x.classList.toggle('on',+x.dataset.for===i));sl.dispatchEvent(new CustomEvent('slide',{detail:i}))};
 tr.addEventListener('scroll',()=>{clearTimeout(tr._t);tr._t=setTimeout(mark,80)});mark();
 const stop=()=>{clearInterval(tm);tm=null};
 dots&&[...dots.children].forEach((d,i)=>d.onclick=()=>{stop();go(i)});
 sl.querySelector('.prev')&&(sl.querySelector('.prev').onclick=()=>{stop();go(cur-1)});
 sl.querySelector('.next')&&(sl.querySelector('.next').onclick=()=>{stop();go(cur+1)});
 sl.querySelectorAll('[data-for]').forEach(x=>x.onclick=()=>{stop();go(+x.dataset.for)});
 sl.addEventListener('keydown',e=>{if(e.key==='ArrowRight'){stop();go(cur+1)}if(e.key==='ArrowLeft'){stop();go(cur-1)}});
 if(auto&&!matchMedia('(prefers-reduced-motion: reduce)').matches){tm=setInterval(()=>go(cur+1),auto);tr.addEventListener('pointerdown',stop,{once:true})}});

/* mock tabs */
$$('.mock').forEach(m=>{const b=[...m.querySelectorAll('.mtabs button')],p=[...m.querySelectorAll('.mpane')];b.forEach((x,i)=>x.onclick=()=>{b.forEach((y,j)=>y.classList.toggle('on',i===j));p.forEach((y,j)=>y.hidden=i!==j)})});

/* auth */
const G='<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="#4285F4" d="M23.5 12.3c0-.8-.1-1.6-.2-2.3H12v4.5h6.5c-.3 1.5-1.1 2.7-2.4 3.6v3h3.9c2.3-2.1 3.5-5.2 3.5-8.8z"/><path fill="#34A853" d="M12 24c3.2 0 6-1.1 7.9-2.9l-3.9-3c-1.1.7-2.4 1.2-4 1.2-3.1 0-5.7-2.1-6.6-4.9H1.4v3.1C3.4 21.4 7.4 24 12 24z"/><path fill="#FBBC05" d="M5.4 14.4c-.2-.7-.4-1.5-.4-2.4s.1-1.6.4-2.4V6.5H1.4C.5 8.2 0 10 0 12s.5 3.8 1.4 5.5l4-3.1z"/><path fill="#EA4335" d="M12 4.8c1.8 0 3.3.6 4.6 1.8l3.4-3.4C17.9 1.2 15.2 0 12 0 7.4 0 3.4 2.6 1.4 6.5l4 3.1c.9-2.8 3.5-4.8 6.6-4.8z"/></svg>';
function openM(h){$('#modal').innerHTML='<button class="x" aria-label="Close" onclick="document.getElementById(\'ov\').classList.remove(\'on\')">&times;</button>'+h;$('#ov').classList.add('on')}
const closeM=()=>$('#ov').classList.remove('on');
$('#ov')&&($('#ov').onclick=e=>{if(e.target.id==='ov')closeM()});
function authForm(mode='register',next){
 const nx=next||'';
 openM(`<h3>${mode==='login'?T.welcome:T.create}</h3><p class="mut">${mode==='login'?T.sub1:T.sub2}</p>
 <a class="gbtn" href="/auth/google?open=${encodeURIComponent(nx||'account')}">${G}${T.g}</a><div class="or"><span>${T.or}</span></div>
 <div class="sw"><button class="${mode==='register'?'on':''}" id="tR">${T.tc}</button><button class="${mode==='login'?'on':''}" id="tL">${T.ts}</button></div>
 <form id="af"><input id="ahp" name="website" tabindex="-1" autocomplete="off" class="hp" aria-hidden="true">${mode==='register'?`<label>${T.name}</label><input id="an" required autocomplete="name">`:''}
 <label>${T.email}</label><input id="ae" type="email" required autocomplete="email"><label>${T.pass}</label><input id="ap" type="password" required minlength="6" autocomplete="${mode==='login'?'current-password':'new-password'}">
 <div id="aa"></div><button class="btn" style="width:100%;margin-top:18px" id="ab">${mode==='login'?T.ts:T.tc}</button></form>`);
 $('#tR').onclick=()=>authForm('register',next);$('#tL').onclick=()=>authForm('login',next);
 const opened=Date.now();
 $('#af').onsubmit=async e=>{e.preventDefault();if($('#ahp').value)return;if(Date.now()-opened<1200){$('#aa').innerHTML=`<div class="alert e">${T.retry}</div>`;return}
  const b=$('#ab');b.disabled=true;
  try{const p={email:$('#ae').value.trim(),password:$('#ap').value};if(mode==='register')p.name=$('#an').value.trim();
   await api(mode==='login'?'/api/auth/login':'/api/auth/register',{method:'POST',body:JSON.stringify(p)});
   await boot();closeM();toast(T.signed+(SL.user?.name||p.email));
   if(next==='chat'){toggleChat();return}if(next==='start'){location.href=SL.startHref;return}
  }catch(err){$('#aa').innerHTML=`<div class="alert e">${esc(err.message)}</div>`;b.disabled=false}}}
async function boot(){try{const d=await api('/api/bootstrap');SL.user=d.user||null;SL.data=d}catch(e){}nav();document.dispatchEvent(new Event('sl:boot'))}
function nav(){const b=$('#authBtn');if(!b)return;b.innerHTML=USER+`<span>${SL.user?T.account:T.signin}</span>`;b.onclick=()=>SL.user?location.href=SL.startHref:authForm('login');
 if(SL.user?.role==='admin'&&!$('#viewSw')){const s=document.createElement('button');s.id='viewSw';s.className='lang';s.textContent=LANG==='es'?T.viewUS:T.viewMX;s.onclick=()=>{try{localStorage.setItem('sl_view',LANG==='es'?'en':'es')}catch(e){}location.href=ALT};b.before(s)}
 if(SL.user?.role!=='admin'){try{localStorage.removeItem('sl_view')}catch(e){}}}
$$('[data-start]').forEach(b=>b.addEventListener('click',e=>{e.preventDefault();SL.user?location.href=SL.startHref:authForm('register','start')}));
/* google return */
{const p=new URLSearchParams(location.search);if(p.get('auth')==='google_err'){history.replaceState({},'',location.pathname);setTimeout(()=>{toast(T.gerr);authForm('login')},300)}
 if(p.get('auth')==='google_ok'){history.replaceState({},'',location.pathname);document.addEventListener('sl:boot',()=>{toast(T.signed+(SL.user?.name||''));if(p.get('open')==='start')location.href=SL.startHref;if(p.get('open')==='chat')toggleChat()},{once:true})}}

/* chat: sign-in required + anti-spam */
const SPAM={t:[],open:0};
function chatGate(){const g=!SL.user;$('#cgate').style.display=g?'block':'none';$('#msgs').style.display=g?'none':'flex';$('#cf').style.display=g?'none':'flex'}
let cid;try{cid=localStorage.getItem('sl_cid')||('c'+Math.random().toString(36).slice(2,12));localStorage.setItem('sl_cid',cid)}catch(e){cid='c'+Date.now()}
let chatT=null;
async function loadMsgs(){try{const d=await api('/api/chat/messages?cid='+encodeURIComponent(cid));const m=d.messages||[];
 $('#msgs').innerHTML=(m.length?m:[{from:'admin',message:T.hi}]).map(x=>`<div class="m ${(x.sender||x.from||x.role)==='admin'?'':'me'}">${esc(x.message||x.text)}</div>`).join('');$('#msgs').scrollTop=1e9}catch(e){$('#msgs').innerHTML=`<div class="m">${T.hi}</div>`}}
function toggleChat(){const on=$('#cw').classList.toggle('on');$('.chat').classList.toggle('open',on);chatGate();clearInterval(chatT);if(on)SPAM.open=Date.now();if(on&&SL.user){loadMsgs();chatT=setInterval(loadMsgs,5000)}}
window.toggleChat=toggleChat;
if($('#cw')){$('#cgate button').onclick=()=>{toggleChat();authForm('login','chat')};
 $('#cf').onsubmit=async e=>{e.preventDefault();if(!SL.user)return;const v=$('#ci').value.trim();if(!v)return;const now=Date.now();
  if($('#chp').value)return;if(now-SPAM.open<1500)return toast(T.wait);SPAM.t=SPAM.t.filter(x=>now-x<60000);
  if(SPAM.t.length&&now-SPAM.t.at(-1)<3000)return toast(T.fast);if(SPAM.t.length>=5)return toast(T.many);
  if((v.match(/https?:\/\/|www\./gi)||[]).length>3)return toast(T.links);if(/(.)\1{12,}/.test(v))return toast(T.spam);SPAM.t.push(now);
  $('#ci').value='';try{await api('/api/chat/send',{method:'POST',body:JSON.stringify({cid,name:SL.user?.name||'Visitor',email:SL.user?.email||'',message:v})})}catch(err){toast(err.message)}loadMsgs()}}
boot();
}
(function(){const n=document.getElementById('names');if(!n)return;const bs=[...n.querySelectorAll('button')],img=document.querySelector('#stg img'),a=document.getElementById('stg'),cap=document.getElementById('cap2');let i=0,tm;
const go=k=>{i=k;bs.forEach((b,j)=>b.classList.toggle('on',j===k));const b=bs[k];img.style.opacity=0;setTimeout(()=>{img.src=b.dataset.src;img.style.opacity=1},250);a.href=b.dataset.url;const su=document.getElementById('stgu');if(su)su.textContent=b.dataset.url.replace('https://','');const p=b.dataset.cap.split(', ');cap.innerHTML='<b>'+p[0]+'</b>, '+p.slice(1).join(', ')};
bs.forEach((b,j)=>{b.onclick=()=>{go(j);clearTimeout(tm);tm=setTimeout(()=>go(0),8000)};b.onmouseenter=()=>{clearTimeout(tm);go(j)}});n.onmouseleave=()=>{clearTimeout(tm);tm=setTimeout(()=>go(0),1500)}})();
addEventListener('scroll',()=>document.querySelector('nav.top')?.classList.toggle('scd',scrollY>10),{passive:true});
