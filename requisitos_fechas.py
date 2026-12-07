import streamlit as st
import streamlit.components.v1 as components

_REQUISITOS_FECHAS_HTML = r"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Ley 21.659: requisitos y fechas</title>
<style>
:root{
  --bg:#f4f6fa;--card:#fff;--ink:#14213d;--mut:#5b6678;--acc:#1d4ed8;--acc2:#e8eefc;
  --line:#d9e0ee;--ok:#15803d;--okbg:#e3f6e9;--warn:#b45309;--uni:#1e3a5f;--skin:#f1c9a5;
}
@media (prefers-color-scheme:dark){
  :root:not([data-theme="light"]){
    --bg:#0f1624;--card:#18223a;--ink:#eef2fb;--mut:#a3aec4;--acc:#7da4ff;--acc2:#22305a;
    --line:#2a3857;--ok:#5fd68a;--okbg:#17382a;--warn:#f0b35a;--uni:#2d5a94;--skin:#e3b58f;
  }
}
*{box-sizing:border-box}
html,body{
  margin:0;padding:0;background:transparent;color:var(--ink);
  font-family:'Inter',system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;
  -webkit-text-size-adjust:100%;
}
.w{max-width:760px;margin:0 auto;padding:4px}
.card{
  background:var(--card);border:1.5px solid #cbd5e1;border-radius:14px;
  padding:13px 14px;margin-bottom:10px;box-shadow:0 3px 10px rgba(15,23,42,0.05);
}
.top{display:flex;gap:11px;align-items:center;border-left:5px solid #0284c7}
svg.g{width:70px;flex:none;background:var(--acc2);border-radius:12px;border:1px solid #93c5fd}
.mouth{transform-origin:75px 86px}.talk .mouth{animation:t .28s infinite alternate}
@keyframes t{from{transform:scaleY(.3)}to{transform:scaleY(1.4)}}
.bub{flex:1;font-size:.88rem;line-height:1.38}
.bub b{display:block;margin-bottom:2px;font-weight:800}
.tabs{
  display:flex;gap:6px;overflow-x:auto;-webkit-overflow-scrolling:touch;
  margin-bottom:10px;padding-bottom:4px;
}
button{
  font:inherit;font-size:.83rem;color:var(--ink);background:var(--card);
  border:1.5px solid #93c5fd;border-radius:10px;padding:7px 11px;min-height:38px;
  cursor:pointer;white-space:nowrap;font-weight:700;touch-action:manipulation;
}
button:hover{background:#e0f2fe}
button.on{background:#1e3a5f;border-color:#1e3a5f;color:#fff}
.snd{margin-top:6px;font-size:.82rem;padding:5px 10px;min-height:36px}
h3{margin:0 0 10px;font-size:1.03rem;font-weight:800}
.chk{
  display:flex;gap:10px;align-items:flex-start;padding:10px;
  border:1px solid var(--line);border-radius:11px;margin-bottom:7px;cursor:pointer;background:#fafcff;
  touch-action:manipulation;
}
.chk input{width:20px;height:20px;margin-top:2px;accent-color:#1e3a5f;flex:none}
.chk.y{background:var(--okbg);border-color:var(--ok)}
.chk small{display:block;color:var(--mut);margin-top:2px;line-height:1.35}
.meter{height:11px;background:var(--line);border-radius:99px;overflow:hidden;margin:8px 0}
.meter i{display:block;height:100%;width:0;background:var(--ok);transition:width .35s}
.res{font-weight:700;font-size:.88rem;margin:4px 0 10px}
.tl{position:relative;margin-left:10px;padding-left:18px;border-left:3px solid var(--line)}
.ev{position:relative;margin-bottom:11px;cursor:pointer;touch-action:manipulation}
.ev:before{
  content:"";position:absolute;left:-27px;top:4px;width:14px;height:14px;
  border-radius:50%;background:var(--card);border:3px solid var(--mut);
}
.ev.past:before{background:var(--ok);border-color:var(--ok)}
.ev.next:before{border-color:var(--warn);background:var(--warn)}
.ev .d{font-size:.78rem;color:var(--mut);font-weight:600}
.ev .t{font-weight:700;font-size:.9rem}
.ev .x{
  display:none;margin-top:5px;padding:8px 10px;background:var(--acc2);
  border-radius:10px;font-size:.85rem;line-height:1.4;
}
.ev.open .x{display:block}
.pill{
  display:inline-block;font-size:.7rem;padding:1px 7px;border-radius:99px;
  background:var(--acc2);color:var(--acc);margin-left:6px;font-weight:700;
}
label{display:block;font-size:.82rem;color:var(--mut);margin:8px 0 4px;font-weight:600}
input[type=date],select{
  font:inherit;font-size:.9rem;width:100%;padding:9px 10px;min-height:42px;
  border-radius:10px;border:1.5px solid #93c5fd;background:var(--card);color:var(--ink);
}
.big{font-size:1.25rem;font-weight:800;margin:8px 0 6px}
.row{display:flex;gap:8px;margin:8px 0;flex-wrap:wrap}
.row>div{flex:1;min-width:130px;background:var(--acc2);border-radius:11px;padding:9px 11px}
.row small{color:var(--mut);display:block;font-size:.76rem}
.stp{border:1px solid var(--line);border-radius:11px;margin-bottom:7px;overflow:hidden;background:#fafcff}
.stp>div:first-child{
  display:flex;gap:9px;align-items:center;padding:10px 11px;min-height:44px;
  cursor:pointer;font-weight:700;font-size:.88rem;touch-action:manipulation;
}
.n{
  flex:none;width:24px;height:24px;border-radius:50%;background:#1e3a5f;color:#fff;
  display:grid;place-items:center;font-size:.8rem;font-weight:800;
}
.stp .x{display:none;padding:0 12px 10px 44px;font-size:.85rem;line-height:1.42}
.stp.open .x{display:block}
.note{color:var(--mut);font-size:.74rem;margin:4px 2px 0;line-height:1.35}
@media (max-width:600px){
  svg.g{width:58px}
  button,.snd{min-height:42px}
  .big{font-size:1.12rem}
}
</style>
</head>
<body>
<div class="w">
  <div class="card top" id="hd">
    <svg class="g" viewBox="0 0 150 130" aria-label="Adrián">
      <path d="M25 130 Q25 100 75 100 Q125 100 125 130Z" fill="var(--uni)"/>
      <path d="M62 100 L75 118 L88 100Z" fill="#fff"/>
      <circle cx="75" cy="64" r="34" fill="var(--skin)"/>
      <path d="M38 54 Q40 22 75 20 Q110 22 112 54Z" fill="var(--uni)"/>
      <rect x="34" y="50" width="82" height="9" rx="4" fill="#12263f"/><rect x="68" y="30" width="14" height="10" rx="2" fill="#f5c542"/>
      <circle cx="61" cy="66" r="3.4" fill="#222"/><circle cx="89" cy="66" r="3.4" fill="#222"/>
      <ellipse class="mouth" cx="75" cy="86" rx="8" ry="4" fill="#8a2f2f"/>
    </svg>
    <div class="bub">
      <b>Adrián</b>
      <span id="say"></span><br>
      <button class="snd" id="snd">🔊 Escuchar</button>
    </div>
  </div>
  <div class="tabs" id="tabs"></div>
  <div id="view"></div>
  <p class="note">Contenido informativo, no es asesoría legal. Fuentes: Ley 21.659 (BCN), Ley 21.825 y fichas de ChileAtiende. Trámites solo en segprivada.minsegpublica.gob.cl con Clave Única. Ayuda oficial: 101.</p>
</div>
<script>
var REQ=[
["Ser mayor de edad","Tener 18 años cumplidos."],
["Enseñanza media completa o equivalente","Se acredita con el certificado de estudios del Ministerio de Educación."],
["Salud física y psíquica compatible con la función","Se pide certificado médico y psicológico (los cursos indican máximo 6 meses de antigüedad)."],
["Sin condenas por crimen o simple delito","Se revisa con el certificado de antecedentes (los cursos piden máximo 30 días)."],
["Sin condenas por violencia intrafamiliar","También forma parte de los requisitos generales del artículo 46."],
["Entender y comunicarse en castellano","Requisito general del artículo 46."],
["Situación militar al día, cuando corresponda","Se pide a quienes deben acreditarla."],
["Residencia definitiva, si eres extranjero","Las personas extranjeras deben tenerla para trabajar en seguridad privada."],
["Aprobar el curso y el examen de capacitación","Sin curso aprobado no puedes ejercer como guardia (artículo 50)."]
];
var EV=[
["2024-03-21","Se publica la Ley 21.659","Queda publicada en el Diario Oficial la nueva ley de seguridad privada, que reúne toda la regulación en un solo texto."],
["2025-05-27","Se publica el Reglamento","El decreto 209 detalla cómo se aplica la ley. La ley entraba en vigencia 6 meses después del último reglamento."],
["2025-11-28","La ley entra en vigencia","Desde este día rige el nuevo sistema. Los trámites se hacen en la Plataforma de Seguridad Privada."],
["2026-05-15","Ley 21.825: más plazo","Amplía a 18 meses (desde la vigencia) el plazo para presentar estudios de seguridad y la prórroga de la última autorización anterior. Verifica el detalle en bcn.cl.","mayo de 2026"],
["2027-05-28","Fin aproximado de los 18 meses","18 meses desde el 28-nov-2025. Es una fecha referencial: tu plazo real depende del vencimiento de tu autorización anterior. Confírmalo en la plataforma."]
];
var STP=[
["Reúne tus requisitos","Revisa la pestaña «Requisitos». Pide con tiempo tus certificados de antecedentes y de salud, porque tienen fecha de caducidad."],
["Haz el curso autorizado","Elige un organismo de capacitación autorizado por la Subsecretaría. Los cursos de formación de guardia suelen indicar 90 horas. Pregunta siempre si está autorizado antes de pagar."],
["Rinde y aprueba el examen","Según los organismos de capacitación, el examen se rinde ante Carabineros. Confirma el lugar y la fecha con tu curso."],
["Entra a la plataforma con Clave Única","Solo en segprivada.minsegpublica.gob.cl. Nunca compartas tu Clave Única ni se la des a un intermediario."],
["Sube tus documentos y solicita","Foto, cédula, certificados, curso aprobado y declaración jurada. Guarda tu número de solicitud y los comprobantes."],
["Recibe y porta tu credencial","La autorización dura 4 años para guardias (2 para vigilantes privados). La credencial debe portarse siempre durante el servicio."],
["Renueva a tiempo","Antes de que venza debes aprobar un curso de perfeccionamiento (los cursos indican 36 horas). No esperes al último día."]
];
var NAR={
req:"Marca los requisitos que cumples. Los pide el artículo 46 de la ley, y para guardia además necesitas aprobar el curso. Toca cada uno para ver el detalle.",
fec:"Esta es la línea de tiempo de la ley. Toca cada fecha para ver qué pasó. En verde está lo que ya ocurrió, en naranja lo que viene.",
cal:"Ingresa la fecha en que te dieron tu autorización y calculo cuándo vence. Guardias: cuatro años. Vigilantes privados: dos años.",
tra:"Este es el paso a paso para sacar tu credencial. Toca cada paso para ver qué debes hacer."
};
var M=[
  {id:"req",n:"✅ Requisitos",r:rReq},
  {id:"fec",n:"📅 Fechas",r:rFec},
  {id:"cal",n:"🧮 Calculadora",r:rCal},
  {id:"tra",n:"🪪 Trámite",r:rTra}
];
var $=function(x){return document.getElementById(x)},cur="req",ck={};
function F(d){return new Date(d+"T12:00:00")}
function fmt(d){return d.toLocaleDateString("es-CL",{day:"numeric",month:"long",year:"numeric"})}
function rReq(v){
  var k=Object.keys(ck).filter(function(x){return ck[x]}).length,t=REQ.length;
  v.innerHTML='<div class="card"><h3>¿Cumples los requisitos de guardia?</h3><div class="meter"><i style="width:'+(k/t*100)+'%"></i></div><div class="res">'+k+' de '+t+' listos'+(k==t?" 🎉 Ya puedes pedir tu autorización":"")+'</div>'+
  REQ.map(function(q,i){
    return'<label class="chk'+(ck[i]?" y":"")+'"><input type="checkbox" data-i="'+i+'"'+(ck[i]?" checked":"")+'><span><b>'+q[0]+'</b><small>'+q[1]+'</small></span></label>';
  }).join("")+'</div>';
  v.querySelectorAll("input").forEach(function(e){
    e.onchange=function(){ck[e.dataset.i]=e.checked;rReq(v)};
  });
}
function rFec(v){
  var h=new Date(),nx=false;
  v.innerHTML='<div class="card"><h3>Línea de tiempo</h3><div class="tl">'+EV.map(function(e){
    var d=F(e[0]),p=d<=h,c=p?"past":(!nx?"next":"");
    if(!p&&!nx)nx=true;
    var dias=Math.round((d-h)/864e5),tag=p?"":'<span class="pill">faltan '+dias+' días</span>';
    return'<div class="ev '+c+'"><div class="d">'+(e[3]||fmt(d))+tag+'</div><div class="t">'+e[1]+'</div><div class="x">'+e[2]+'</div></div>';
  }).join("")+'</div></div>';
  v.querySelectorAll(".ev").forEach(function(e){
    e.onclick=function(){e.classList.toggle("open")};
  });
}
function rCal(v){
  v.innerHTML='<div class="card"><h3>¿Cuándo vence mi autorización?</h3><label>Tipo</label><select id="tp"><option value="4">Guardia, portero, nochero o rondín (4 años)</option><option value="2">Vigilante privado (2 años)</option></select><label>Fecha en que te autorizaron</label><input type="date" id="fd"><div id="out"></div></div>';
  function go(){
    var f=$("fd").value,o=$("out");
    if(!f){o.innerHTML='<p class="note">Elige una fecha para calcular.</p>';return}
    var d=F(f);
    d.setFullYear(d.getFullYear()+ +$("tp").value);
    var a=new Date(d);a.setMonth(a.getMonth()-3);
    var dias=Math.round((d-new Date())/864e5);
    o.innerHTML='<div class="big">Vence el '+fmt(d)+'</div><div class="row"><div><small>Días restantes</small><b>'+(dias<0?"Vencida hace "+(-dias):dias)+'</b></div><div><small>Empieza tu perfeccionamiento a más tardar</small><b>'+fmt(a)+'</b></div></div><p class="note">La fecha de aviso es solo una sugerencia de 3 meses antes. Confirma tu vencimiento real en la plataforma oficial.</p>';
  }
  $("fd").onchange=go;$("tp").onchange=go;go();
}
function rTra(v){
  v.innerHTML='<div class="card"><h3>Paso a paso para tu credencial</h3>'+STP.map(function(s,i){
    return'<div class="stp"><div><span class="n">'+(i+1)+'</span>'+s[0]+'</div><div class="x">'+s[1]+'</div></div>';
  }).join("")+'</div>';
  v.querySelectorAll(".stp>div:first-child").forEach(function(e){
    e.onclick=function(){e.parentNode.classList.toggle("open")};
  });
}
var sy=window.speechSynthesis;
function stopV(){try{sy&&sy.cancel()}catch(e){}$("hd").classList.remove("talk")}
function show(id){
  cur=id;stopV();$("say").textContent=NAR[id];
  $("tabs").innerHTML=M.map(function(m){
    return'<button class="'+(m.id==id?"on":"")+'" data-id="'+m.id+'">'+m.n+'</button>';
  }).join("");
  $("tabs").querySelectorAll("button").forEach(function(b){
    b.onclick=function(){show(b.dataset.id)};
  });
  M.filter(function(m){return m.id==id})[0].r($("view"));
}
$("snd").onclick=function(){
  if(!sy||typeof SpeechSynthesisUtterance==="undefined"){return}
  if(sy.speaking){stopV();return}
  try{
    var vs=sy.getVoices()||[];
    var v=vs.find(function(x){return/es[-_]CL/i.test(x.lang)})||vs.find(function(x){return/^es/i.test(x.lang)});
    var u=new SpeechSynthesisUtterance(NAR[cur]);
    u.lang=v?v.lang:"es-CL";if(v)u.voice=v;u.rate=0.96;
    u.onstart=function(){$("hd").classList.add("talk")};
    u.onend=u.onerror=function(){$("hd").classList.remove("talk")};
    sy.speak(u);
  }catch(e){}
};
show("req");
</script>
</body>
</html>
"""


def render_requisitos_fechas(height: int = 590) -> None:
  """Muestra el módulo interactivo con voz de requisitos, fechas, calculadora y trámite."""
  st.markdown(
      '<div class="panel-titulo">📋 Requisitos, Fechas y Vencimiento — Ley N° 21.659</div>',
      unsafe_allow_html=True,
  )
  components.html(_REQUISITOS_FECHAS_HTML, height=height, scrolling=True)