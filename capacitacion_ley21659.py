import streamlit as st
import streamlit.components.v1 as components

_CAPACITACION_HTML = r"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Capacitación Ley 21.659: qué, cómo, dónde y cuándo</title>
<style>
:root{--bg:#f4f6fa;--card:#fff;--ink:#14213d;--mut:#5b6678;--acc:#1d4ed8;--acc2:#e8eefc;--line:#d9e0ee;--ok:#15803d;--okbg:#e3f6e9;--bad:#c62828;--badbg:#fdeaea;--uni:#1e3a5f;--skin:#f1c9a5;
box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#0f1624;--card:#18223a;--ink:#eef2fb;--mut:#a3aec4;--acc:#7da4ff;--acc2:#22305a;--line:#2a3857;--ok:#5fd68a;--okbg:#17382a;--bad:#ff7b7b;--badbg:#3a1f26;--uni:#2d5a94;--skin:#e3b58f;color-scheme:dark}}
:root[data-theme="dark"]{--bg:#0f1624;--card:#18223a;--ink:#eef2fb;--mut:#a3aec4;--acc:#7da4ff;--acc2:#22305a;--line:#2a3857;--ok:#5fd68a;--okbg:#17382a;--bad:#ff7b7b;--badbg:#3a1f26;--uni:#2d5a94;--skin:#e3b58f;color-scheme:dark}
*{box-sizing:border-box}
html,body{margin:0;background:transparent;color:var(--ink);font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
.w{width:100%;max-width:760px;margin:0 auto;padding:4px}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;overflow:hidden;margin-bottom:10px}
.head{display:flex;gap:10px;align-items:center;padding:10px 12px}
svg.g{width:58px;flex:none;background:var(--acc2);border-radius:12px}
.mouth{transform-origin:75px 86px}.talk .mouth{animation:t .28s infinite alternate}
@keyframes t{from{transform:scaleY(.3)}to{transform:scaleY(1.4)}}
.head h2{margin:0;font-size:1rem}.head small{color:var(--mut)}
.chips{display:flex;gap:5px;margin-left:auto;flex-wrap:wrap;justify-content:flex-end}
.chip{font-size:.7rem;padding:2px 7px;border-radius:99px;background:var(--line);color:var(--mut);font-weight:600}
.chip.on{background:var(--acc);color:#fff}
#vis{background:var(--acc2)}#vis svg{display:block;width:100%;max-height:250px}
.rv{opacity:0;transform:translateY(8px);transition:opacity .5s,transform .5s}.rv.sh{opacity:1;transform:none}
.c{fill:var(--card);stroke:var(--line);stroke-width:1.5}.a{fill:var(--acc)}.b{fill:var(--acc2);stroke:var(--line)}.ok{fill:var(--ok)}.bad{fill:var(--bad)}.okb{fill:var(--okbg);stroke:var(--ok)}.badb{fill:var(--badbg);stroke:var(--bad)}
.t{fill:var(--ink);font:600 11px system-ui}.s{fill:var(--mut);font:10px system-ui}.w2{fill:#fff;font:700 11px system-ui}.ln{stroke:var(--mut);stroke-width:3;stroke-linecap:round}
.do{padding:9px 13px;background:var(--okbg);font-size:.9rem;line-height:1.38}
.sub{background:#000c;color:#fff;padding:9px 13px;font-size:.86rem;line-height:1.38;min-height:60px}
.bar{height:5px;background:var(--line)}.bar i{display:block;height:100%;width:0;background:var(--acc);transition:width .3s}
.ctl{display:flex;gap:7px;align-items:center;padding:9px 11px;flex-wrap:wrap}
button{font:inherit;color:var(--ink);background:var(--card);border:1px solid var(--line);border-radius:10px;padding:7px 11px;min-height:36px;cursor:pointer;touch-action:manipulation}
button.p{background:var(--acc);color:#fff;border-color:var(--acc);font-weight:600}
.dots{display:flex;gap:6px;margin-left:auto}.dots i{width:10px;height:10px;border-radius:50%;background:var(--line);cursor:pointer}.dots i.on{background:var(--acc)}.dots i.dn{background:var(--ok)}
#quiz{padding:13px}#quiz h3{margin:0 0 8px}
.opt{display:block;width:100%;text-align:left;margin-bottom:7px;padding:10px}
.opt.y{background:var(--okbg);border-color:var(--ok)}.opt.n{background:var(--badbg);border-color:var(--bad)}
.fb{margin:8px 0;font-size:.88rem;line-height:1.38}
.note{color:var(--mut);font-size:.74rem;margin:4px 2px 8px;line-height:1.35}
:root:root:root{--bg:#030814;--card:rgba(13,28,58,.78);--ink:#eaf3ff;--mut:#8fa8cc;--acc:#22d3ee;--acc2:rgba(34,211,238,.10);--line:rgba(80,140,220,.35);--ok:#34d399;--okbg:rgba(52,211,153,.14);--bad:#fb7185;--badbg:rgba(251,113,133,.14);color-scheme:dark}
.card{background:rgba(8,18,40,.85);border:1px solid var(--line);box-shadow:0 8px 28px #0006}
.head{background:linear-gradient(90deg,#0a1c3f,#071228);border-bottom:1px solid var(--line)}
svg.g{display:none}
.lg{font-weight:800;letter-spacing:.06em;font-size:.88rem;line-height:1.1}.lg small{display:block;font-weight:500;letter-spacing:.14em;font-size:.58rem;color:var(--acc)}
.head h2{font-size:.92rem;color:var(--mut);font-weight:500}
.chip.on{background:var(--acc);color:#02131f;box-shadow:0 0 12px #22d3ee88}
button.p{color:#02131f;background:linear-gradient(90deg,#22d3ee,#60a5fa);border:0;box-shadow:0 0 16px #22d3ee66}
.w2{fill:#02131f}
.stage{position:relative;display:grid;grid-template-columns:34% 1fr;min-height:245px;overflow:hidden;background:linear-gradient(135deg,#061230,#0a2a55 55%,#06122b)}
.bgfx{position:absolute;inset:0;background:linear-gradient(transparent 95%,#22d3ee22 96%) 0 0/100% 28px,linear-gradient(90deg,transparent 95%,#22d3ee22 96%) 0 0/28px 100%;animation:gr 14s linear infinite;-webkit-mask-image:linear-gradient(#000,transparent 90%);mask-image:linear-gradient(#000,transparent 90%)}
@keyframes gr{to{background-position:0 28px,28px 0}}
.orb{position:absolute;border-radius:50%;filter:blur(40px);opacity:.5;animation:fl 9s ease-in-out infinite alternate}
.o1{width:180px;height:180px;background:#2563eb;left:-30px;top:-20px}.o2{width:200px;height:200px;background:#06b6d4;right:-40px;bottom:-60px;animation-delay:-4s}
@keyframes fl{to{transform:translate(30px,20px) scale(1.15)}}
#foto{display:none;position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.38;animation:kb 18s ease-in-out infinite alternate}
@keyframes kb{from{transform:scale(1)}to{transform:scale(1.12) translate(-1.5%,-1%)}}
#vis{position:relative;background:transparent;align-self:center;padding:6px}
#vis.in{animation:sl .6s cubic-bezier(.2,.8,.2,1)}
@keyframes sl{from{opacity:0;transform:translateX(30px) scale(.97)}}
#vis svg{filter:drop-shadow(0 8px 18px #0008)}
.pres{position:relative;align-self:end}.pres svg{display:block;width:100%;max-height:255px}
.m2{transform-box:fill-box;transform-origin:center}.talk ~ .stage .m2{animation:t .28s infinite alternate}
.lt{position:absolute;left:8px;bottom:8px;background:linear-gradient(90deg,#22d3ee,#2563eb);color:#02131f;padding:5px 11px 5px 8px;border-radius:4px 12px 12px 4px;font-size:.74rem;line-height:1.15;box-shadow:0 6px 18px #0008;animation:sl .7s}
.lt b{display:block;font-size:.88rem}
@media(max-width:560px){.stage{grid-template-columns:29% 1fr;min-height:210px}.lt span,.lg small{display:none}}
.do{border-top:1px solid var(--line)}
.sub{background:#02060f}
</style>
</head>
<body>
<div class="w">
 <div class="card" id="main">
  <div class="head" id="hd">
   <svg class="g" viewBox="0 0 150 130" aria-label="Guía de seguridad">
    <path d="M25 130 Q25 100 75 100 Q125 100 125 130Z" fill="var(--uni)"/><path d="M62 100 L75 118 L88 100Z" fill="#fff"/>
    <circle cx="75" cy="64" r="34" fill="var(--skin)"/><path d="M38 54 Q40 22 75 20 Q110 22 112 54Z" fill="var(--uni)"/>
    <rect x="34" y="50" width="82" height="9" rx="4" fill="#12263f"/><rect x="68" y="30" width="14" height="10" rx="2" fill="#f5c542"/>
    <circle cx="61" cy="66" r="3.4" fill="#222"/><circle cx="89" cy="66" r="3.4" fill="#222"/>
    <ellipse class="mouth" cx="75" cy="86" rx="8" ry="4" fill="#8a2f2f"/>
   </svg>
   <svg width="32" height="32" viewBox="0 0 40 40" aria-hidden="true"><path d="M20 2L36 8V20C36 30 28 36 20 39C12 36 4 30 4 20V8Z" fill="url(#gl)"/><path d="M12 20l6 6l11-13" stroke="#02131f" stroke-width="3.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg><div class="lg">LEY 21.659<small>SEGURIDAD PRIVADA</small></div><div><h2 id="tt"></h2><small id="n"></small></div>
   <div class="chips" id="ch"></div>
  </div>
  <div class="stage"><div class="bgfx"></div><div class="orb o1"></div><div class="orb o2"></div><img id="foto" alt="">
<div class="pres"><svg viewBox="0 0 200 260" role="img" aria-label="Instructor de seguridad"><defs><linearGradient id="gs" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f3cfae"/><stop offset="1" stop-color="#d19f78"/></linearGradient><linearGradient id="gu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2c4f80"/><stop offset="1" stop-color="#10203d"/></linearGradient><linearGradient id="gc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1d3a66"/><stop offset="1" stop-color="#0b1a33"/></linearGradient><linearGradient id="gg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe08a"/><stop offset="1" stop-color="#c58a1a"/></linearGradient><linearGradient id="gl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#22d3ee"/><stop offset="1" stop-color="#2563eb"/></linearGradient></defs>
<ellipse cx="100" cy="256" rx="92" ry="8" fill="#0006"/>
<path d="M8 260Q12 172 100 162Q188 172 192 260Z" fill="url(#gu)"/>
<path d="M26 194L64 176L68 189L30 207Z" fill="#0b1a33" stroke="url(#gg)" stroke-width="2"/><path d="M174 194L136 176L132 189L170 207Z" fill="#0b1a33" stroke="url(#gg)" stroke-width="2"/>
<path d="M82 142V170Q100 184 118 170V142Z" fill="#c8956b"/>
<path d="M76 166L100 210L124 166L112 160L100 176L88 160Z" fill="#eef2f8"/><path d="M95 190H105L109 240L100 250L91 240Z" fill="#0b1d3a"/>
<path d="M136 206h24v17q-12 13-24 0z" fill="url(#gg)"/><rect x="50" y="210" width="36" height="11" rx="2" fill="#eef2f8"/><rect x="54" y="214" width="22" height="2.5" fill="#10203d"/>
<ellipse cx="61" cy="106" rx="7" ry="11" fill="#d9a97f"/><ellipse cx="139" cy="106" rx="7" ry="11" fill="#d9a97f"/>
<ellipse cx="100" cy="102" rx="39" ry="47" fill="url(#gs)"/>
<path d="M62 88Q62 70 76 66L76 96Q66 100 62 88ZM138 88Q138 70 124 66L124 96Q134 100 138 88Z" fill="#2a1d16"/>
<path d="M56 84Q58 40 100 35Q142 40 144 84Q100 70 56 84Z" fill="url(#gc)"/><path d="M50 84Q100 64 150 84Q154 95 100 92Q46 95 50 84Z" fill="#07112a"/><path d="M57 80Q100 66 143 80" stroke="url(#gg)" stroke-width="2.5" fill="none"/>
<path d="M100 44l11 5v9q0 7-11 12q-11-5-11-12v-9z" fill="url(#gg)"/>
<path d="M72 99Q81 94 90 98M110 98Q119 94 128 99" stroke="#2a1d16" stroke-width="3" fill="none" stroke-linecap="round"/>
<ellipse cx="81" cy="107" rx="6" ry="4" fill="#fff"/><ellipse cx="119" cy="107" rx="6" ry="4" fill="#fff"/><circle cx="82" cy="107" r="2.8" fill="#2b1a10"/><circle cx="120" cy="107" r="2.8" fill="#2b1a10"/>
<path d="M100 110Q96 124 101 127" stroke="#b8845c" stroke-width="2" fill="none" stroke-linecap="round"/>
<path d="M80 131Q100 126 120 131Q112 138 100 138Q88 138 80 131Z" fill="#3a2418" opacity=".55"/>
<ellipse class="m2" cx="100" cy="139" rx="9" ry="3.5" fill="#6e2626"/>
<ellipse cx="88" cy="90" rx="16" ry="9" fill="#fff" opacity=".12"/></svg></div>
<div id="vis"></div>
<div class="lt"><b id="lt1"></b><span>Capacitación Ley N° 21.659</span></div></div>
  <div class="do" id="do"></div>
  <div class="sub" id="sub"></div>
  <div class="bar"><i id="pg"></i></div>
  <div class="ctl">
   <button class="p" id="play">▶ Iniciar</button>
   <button id="prev" aria-label="Anterior">⏮</button><button id="next" aria-label="Siguiente">⏭</button>
   <button id="mute">🔊 Voz</button>
   <div class="dots" id="dots"></div>
  </div>
 </div>
 <div class="card" id="qz" style="display:none"><div id="quiz"></div></div>
 <p class="note">Capacitación informativa, no es asesoría legal. Datos marcados con * (horas de cursos, antigüedad de certificados, examen) son lo que informan los organismos de capacitación: confírmalos en la Plataforma de Seguridad Privada (segprivada.minsegpublica.gob.cl) o en el 101.</p>
</div>
<script>
function T(x,y,s,c,a){return "<text x='"+x+"' y='"+y+"' class='"+(c||"t")+"' text-anchor='"+(a||"middle")+"'>"+s+"</text>"}
function R(x,y,w,h,c,r){return "<rect x='"+x+"' y='"+y+"' width='"+w+"' height='"+h+"' rx='"+(r||0)+"' class='"+c+"'/>"}
function C(x,y,r,c){return "<circle cx='"+x+"' cy='"+y+"' r='"+r+"' class='"+c+"'/>"}
function G(s){return "<g class='rv'>"+s+"</g>"}
function K(x,y){return C(x,y,8,"ok")+"<path d='M"+(x-4)+" "+y+"l3 3 l6 -7' stroke='#fff' fill='none' stroke-width='2'/>"}
function X(x,y){return C(x,y,8,"bad")+"<path d='M"+(x-4)+" "+(y-4)+"l8 8M"+(x+4)+" "+(y-4)+"l-8 8' stroke='#fff' fill='none' stroke-width='2'/>"}
var S=[
{k:[1,1,1,1],t:"Bienvenida",do:"Mira las escenas en orden y al final responde la mini evaluación.",
v:"En esta capacitación verás, con imágenes, qué debes hacer, cómo hacerlo, dónde y cuándo, para cumplir con la Ley 21.659 de Seguridad Privada.",
g:function(){var q=["¿Qué?","¿Cómo?","¿Dónde?","¿Cuándo?"],o="";q.forEach(function(x,i){o+=G(C(45+i*76,80,33,"a")+T(45+i*76,85,x,"w2"))});return o+T(160,150,"Las 4 preguntas que responderemos","s")}},
{k:[1,0,0,1],t:"Requisitos para ser guardia",do:"Revisa que cumples cada requisito ANTES de inscribirte en un curso.",
v:"Primero, qué necesitas. Ser mayor de edad. Tener enseñanza media completa. Tener salud física y psíquica compatible con la función. No tener condenas por crimen, simple delito ni violencia intrafamiliar. Y entender el castellano. Si eres extranjero, debes tener residencia definitiva, y la situación militar al día cuando corresponda. Revisa todo esto antes de inscribirte en un curso.",
g:function(){var L=["Mayor de edad","Enseñanza media completa","Salud física y psíquica compatible","Sin condenas ni violencia intrafamiliar","Entender castellano"],o="";L.forEach(function(x,i){var y=10+i*33;o+=G(R(20,y,280,27,"c",8)+K(38,y+13)+T(56,y+17,x,"t","start"))});return o}},
{k:[1,1,0,1],t:"Documentos a reunir",do:"Pide tus certificados poco antes de postular: tienen fecha de caducidad.",
v:"Ahora, cómo lo demuestras. Reúne tu cédula de identidad, tu certificado de enseñanza media, tu certificado de antecedentes, y tus certificados de salud física y psicológica. Según los cursos, el de antecedentes no debe superar 30 días y los de salud, seis meses, así que pídelos cerca del momento de postular. Si corresponde, suma tu situación militar.",
g:function(){var D=[["🪪","Cédula","ambos lados",15,12],["🎓","Enseñanza media","Mineduc",115,12],["📄","Antecedentes","máx. 30 días*",215,12],["🩺","Salud y psicológico","máx. 6 meses*",65,95],["🎖️","Situación militar","si corresponde",165,95]],o="";D.forEach(function(d){o+=G(R(d[3],d[4],90,72,"c",10)+T(d[3]+45,d[4]+30,d[0],"t")+T(d[3]+45,d[4]+49,d[1],"t")+T(d[3]+45,d[4]+63,d[2],"s"))});return o}},
{k:[1,1,1,1],t:"El curso",do:"Pregunta si el organismo está autorizado por la Subsecretaría ANTES de pagar.",
v:"Para ser guardia debes aprobar un curso de formación. Hazlo en un organismo de capacitación autorizado por la Subsecretaría de Prevención del Delito. Los cursos de guardia indican unas 90 horas. Antes de pagar, pregunta si el organismo está autorizado. Sin curso aprobado no puedes ejercer.",
g:function(){return G(R(20,50,90,100,"c",8)+T(65,95,"🏫","t")+T(65,120,"Organismo","t")+T(65,136,"autorizado","t"))+G(R(130,25,170,95,"c",8)+T(215,60,"📚 Curso de formación","t")+T(215,82,"≈ 90 horas*","t")+T(215,102,"Teoría y práctica","s"))+G(K(215,145)+T(228,149,"Sin curso, no se ejerce","s","start"))}},
{k:[1,1,1,1],t:"El examen",do:"Consulta a tu curso el lugar, la fecha y qué documentos llevar al examen.",
v:"Al terminar el curso viene el examen. Según los organismos de capacitación, se rinde ante Carabineros. Confirma con tu curso el lugar, la fecha y qué debes llevar. Aprobar el examen es obligatorio para obtener tu autorización.",
g:function(){return G(R(40,15,120,150,"c",8)+T(100,38,"EXAMEN","t")+"<path d='M58 58h84M58 80h84M58 102h60' class='ln'/>")+G(C(215,70,38,"a")+T(215,66,"Rendir","w2")+T(215,82,"examen*","w2"))+G(R(165,125,100,30,"okb",8)+T(215,145,"Aprobado ✔","t"))}},
{k:[1,1,1,0],t:"La plataforma oficial",do:"Entra solo a segprivada.minsegpublica.gob.cl. Ayuda: llama al 101.",
v:"Con el curso aprobado, haces tu solicitud en la Plataforma de Seguridad Privada, solo en el sitio oficial: segprivada punto minsegpublica punto gob punto cl. Entras con tu Clave Única, completas los pasos, subes tus documentos y guardas tu número de solicitud. Si necesitas ayuda, llama al 101.",
g:function(){return G(R(15,10,290,160,"c",10)+R(15,10,290,26,"b",10)+T(160,28,"🔒 segprivada.minsegpublica.gob.cl","s"))+G(R(85,50,150,30,"a",8)+T(160,70,"Entrar con Clave Única","w2"))+G(R(35,98,120,34,"b",8)+T(95,120,"📎 Subir documentos","t"))+G(R(170,98,120,34,"okb",8)+T(230,120,"✔ Solicitud enviada","t"))+G(T(160,155,"Guarda tu número de solicitud","s"))}},
{k:[1,0,0,1],t:"Tu credencial",do:"Porta tu credencial siempre que estés trabajando.",
v:"Si cumples todo, la Subsecretaría te autoriza. La autorización de guardia dura cuatro años; la de vigilante privado, dos. Y la credencial debes portarla siempre mientras trabajas.",
g:function(){return G(R(60,12,200,120,"c",12)+R(60,12,200,26,"a",12)+T(160,30,"CREDENCIAL DE SEGURIDAD PRIVADA","w2")+C(105,82,24,"b")+T(105,88,"👤","t")+"<path d='M145 66h95M145 84h80M145 102h60' class='ln'/>")+G(R(60,140,95,28,"okb",8)+T(107,158,"Vigencia: 4 años","t"))+G(R(165,140,95,28,"b",8)+T(212,158,"📌 Portar siempre","t"))}},
{k:[1,1,0,1],t:"Cuándo renovar",do:"Empieza el perfeccionamiento con tiempo: con credencial vencida no puedes ejercer.",
v:"Cuándo renovar: antes de que venza. Debes aprobar el curso de perfeccionamiento, que según los cursos dura unas 36 horas. Una buena regla es empezar al menos tres meses antes. Si ya eras guardia antes de la ley, revisa tu fecha de transición: el plazo se amplió a 18 meses desde la vigencia, aproximadamente hasta el 28 de mayo de 2027.",
g:function(){return "<path d='M30 90H290' class='ln'/>"+G(C(30,90,9,"ok")+T(30,70,"Autorización","t")+T(30,120,"Año 0","s"))+G(C(215,90,9,"a")+T(215,70,"Perfeccionamiento","t")+T(215,120,"3 meses antes","s")+T(215,134,"(sugerido)","s"))+G(C(290,90,9,"bad")+T(285,70,"Vence","t")+T(285,120,"Año 4","s"))+G(R(50,145,220,26,"b",8)+T(160,162,"⏰ Curso ≈ 36 horas*","t"))}},
{k:[0,1,1,0],t:"Cuidado con las estafas",do:"Tu Clave Única es personal. Solo trámites en sitios .gob.cl.",
v:"Cuidado con las estafas. Nunca compartas tu Clave Única. No pagues a intermediarios que prometen acelerar el trámite. Desconfía de links que lleguen por WhatsApp o redes. El trámite se hace solo en el sitio oficial, que termina en punto gob punto cl.",
g:function(){var L=["Dar tu Clave Única a otra persona","Pagar por «acelerar» el trámite","Entrar por links de WhatsApp"],o="";L.forEach(function(x,i){var y=12+i*38;o+=G(R(20,y,280,31,"badb",8)+X(40,y+15)+T(58,y+20,x,"t","start"))});return o+G(R(20,128,280,38,"okb",8)+K(40,147)+T(58,152,"Solo sitios .gob.cl · Ayuda 101","t","start"))}}
];
var Q=[
{q:"¿Dónde se hace la solicitud de autorización?",o:["En el sitio oficial de la Plataforma de Seguridad Privada (.gob.cl)","Por un link que llegó a WhatsApp","Con un intermediario que cobra por acelerar"],a:0,e:"Siempre en el sitio oficial, con tu Clave Única. Ayuda: 101."},
{q:"¿Cuánto dura la autorización de un guardia de seguridad?",o:["1 año","4 años","Para siempre"],a:1,e:"Dura 4 años (la de vigilante privado, 2). Renueva antes de que venza."},
{q:"¿Qué haces con tu Clave Única?",o:["Se la doy a quien me ayude con el trámite","La comparto si me lo piden por mensaje","No la comparto con nadie"],a:2,e:"Es personal e intransferible: nadie debe pedírtela."}];
var $=function(x){return document.getElementById(x)},i=0,on=false,mute=false,tms=[],sy=window.speechSynthesis,ch=["¿Qué?","¿Cómo?","¿Dónde?","¿Cuándo?"];
function clr(){tms.forEach(clearTimeout);tms=[];try{if(window.AU){AU.onended=null;AU.pause()}}catch(e){}try{sy&&sy.cancel()}catch(e){}$("hd").classList.remove("talk")}
function draw(){var s=S[i],m=MEDIA[i]||{},fo=$("foto");if(m.foto){fo.src=m.foto;fo.style.display="block"}else{fo.removeAttribute("src");fo.style.display="none"}$("lt1").textContent=s.t;$("vis").classList.remove("in");void $("vis").offsetWidth;$("vis").classList.add("in");$("tt").textContent=s.t;$("n").textContent="Escena "+(i+1)+" de "+S.length;
 $("ch").innerHTML=ch.map(function(c,j){return"<span class='chip"+(s.k[j]?" on":"")+"'>"+c+"</span>"}).join("");
 $("vis").innerHTML="<svg viewBox='0 0 320 180' role='img' aria-label='"+s.t+"'>"+s.g()+"</svg>";
 $("do").innerHTML="👉 <b>Qué hacer:</b> "+s.do;$("sub").textContent=s.v;$("pg").style.width=((i+1)/S.length*100)+"%";
 $("dots").innerHTML=S.map(function(_,j){return"<i class='"+(j==i?"on":j<i?"dn":"")+"' data-j='"+j+"'></i>"}).join("");
 $("dots").querySelectorAll("i").forEach(function(d){d.onclick=function(){go(+d.dataset.j)}});
 document.querySelectorAll(".rv").forEach(function(e){e.classList.add("sh")})}
function go(n){clr();if(n>=S.length){endAll();return}i=Math.max(0,n);$("qz").style.display="none";$("main").style.display="";draw();if(on)say()}
function done(){$("hd").classList.remove("talk");document.querySelectorAll(".rv").forEach(function(e){e.classList.add("sh")});if(!on)return;tms.push(setTimeout(function(){go(i+1)},900))}
function say(){var s=S[i],rv=[].slice.call(document.querySelectorAll(".rv")),dur=Math.max(4500,s.v.length*62),ended=false;
 rv.forEach(function(e){e.classList.remove("sh")});
 rv.forEach(function(e,k){tms.push(setTimeout(function(){e.classList.add("sh")},500+(dur-1500)*k/rv.length))});
 $("hd").classList.add("talk");
 var md=MEDIA[i]||{};if(md.audio&&!mute){try{window.AU=new Audio(md.audio);AU.onended=function(){if(!ended){ended=true;done()}};AU.onerror=function(){if(!ended){ended=true;tms.push(setTimeout(done,dur))}};AU.play().catch(function(){});return}catch(e){}}
 if(mute||!sy||typeof SpeechSynthesisUtterance==="undefined"){tms.push(setTimeout(done,dur));return}
 try{var u=new SpeechSynthesisUtterance(s.v),vs=sy.getVoices(),v=PV(vs);
  u.lang=v?v.lang:"es-CL";if(v)u.voice=v;u.rate=.93;u.pitch=.9;
  u.onend=function(){if(!ended){ended=true;done()}};u.onerror=function(){if(!ended){ended=true;tms.push(setTimeout(done,dur))}};
  tms.push(setTimeout(function(){if(!ended){ended=true;try{sy.cancel()}catch(e){}done()}},dur*2.2+4000));sy.speak(u)}catch(e){tms.push(setTimeout(done,dur))}}
function endAll(){on=false;clr();$("play").textContent="↺ Repetir";$("main").style.display="none";$("qz").style.display="";qi=0;sc=0;rq()}
var MEDIA={};
function PV(vs){var es=vs.filter(function(x){return/^es/i.test(x.lang)});var p=function(x){var n=x.name+" "+x.lang,k=0;if(/natural|neural|online|premium|enhanced|google|microsoft/i.test(n))k+=5;if(/es[-_]CL/i.test(x.lang))k+=3;else if(/es[-_](MX|US|419)/i.test(x.lang))k+=2;if(/diego|jorge|pablo|raul|alvaro|enrique|juan|male|hombre/i.test(n))k+=1;return k};es.sort(function(a,b){return p(b)-p(a)});return es[0]||null}
var qi=0,sc=0;
function rq(){var q=Q[qi];if(!q){$("quiz").innerHTML="<h3>Resultado: "+sc+" de "+Q.length+" "+(sc==Q.length?"🎉":"")+"</h3><p class='fb'>"+(sc==Q.length?"¡Excelente! Ya sabes qué hacer, cómo, dónde y cuándo.":"Repasa las escenas y vuelve a intentarlo.")+"</p><button class='p' id='rs'>↺ Ver la capacitación de nuevo</button> <button id='rt'>Repetir evaluación</button>";
 $("rs").onclick=function(){$("qz").style.display="none";$("main").style.display="";go(0)};$("rt").onclick=function(){qi=0;sc=0;rq()};return}
 $("quiz").innerHTML="<h3>Mini evaluación "+(qi+1)+"/"+Q.length+"</h3><p><b>"+q.q+"</b></p>"+q.o.map(function(o,j){return"<button class='opt' data-j='"+j+"'>"+o+"</button>"}).join("")+"<div class='fb' id='fb'></div>";
 var bs=$("quiz").querySelectorAll(".opt");bs.forEach(function(b){b.onclick=function(){var j=+b.dataset.j;bs.forEach(function(x){x.disabled=true});bs[q.a].classList.add("y");if(j!=q.a)b.classList.add("n");else sc++;
  $("fb").innerHTML=(j==q.a?"✅ ¡Correcto! ":"❌ No es esa. ")+q.e+"<br><br><button class='p' id='nx'>Siguiente</button>";$("nx").onclick=function(){qi++;rq()}}})}
$("play").onclick=function(){if(on){on=false;clr();document.querySelectorAll(".rv").forEach(function(e){e.classList.add("sh")});this.textContent="▶ Continuar";return}
 if(this.textContent.indexOf("Repetir")>-1){go(0)}on=true;this.textContent="⏸ Pausar";$("qz").style.display="none";$("main").style.display="";say()};
$("prev").onclick=function(){go(i-1)};$("next").onclick=function(){go(i+1)};
$("mute").onclick=function(){mute=!mute;this.textContent=mute?"🔇 Solo texto":"🔊 Voz";if(on){clr();say()}};
draw();
</script>
</body>
</html>
"""


def render_capacitacion_ley21659(height: int = 640) -> None:
  """Muestra la capacitación interactiva de 9 escenas y evaluación de Ley N° 21.659."""
  st.markdown(
      '<div class="panel-titulo">🎓 Capacitación Guiada · Ley N° 21.659</div>',
      unsafe_allow_html=True,
  )
  components.html(_CAPACITACION_HTML, height=height, scrolling=True)