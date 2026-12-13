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
  --card:#ffffff;--ink:#0f172a;--mut:#475569;--acc:#1e3a5f;--acc2:#e0f2fe;
  --line:#cbd5e1;--ok:#15803d;--okbg:#dcfce7;--warn:#b45309;--uni:#1e3a5f;--skin:#f1c9a5;
}
*{box-sizing:border-box}
html,body{
  margin:0;padding:0;background:transparent;color:var(--ink);
  font-family:'Inter',system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;
  -webkit-text-size-adjust:100%;
}
.w{width:100%;margin:0 auto;padding:2px}
.card{
  background:var(--card);border:1px solid var(--line);border-radius:12px;
  padding:11px 12px;margin-bottom:8px;
}
.top{display:flex;gap:10px;align-items:center;border-left:4px solid #0284c7}
svg.g{width:56px;flex:none;background:var(--acc2);border-radius:10px;border:1px solid #bae6fd}
.mouth{transform-origin:75px 86px}.talk .mouth{animation:t .28s infinite alternate}
@keyframes t{from{transform:scaleY(.3)}to{transform:scaleY(1.4)}}
.bub{flex:1;font-size:.84rem;line-height:1.34}
.bub b{display:inline;font-weight:800;margin-right:4px}
.snd{
  margin-top:5px;font-size:.78rem;padding:4px 9px;min-height:32px;
  border-radius:8px;border:1px solid #93c5fd;background:#f8fafc;color:var(--ink);
  font-weight:700;cursor:pointer;
}
.tabs{
  display:flex;gap:5px;overflow-x:auto;-webkit-overflow-scrolling:touch;
  margin-bottom:8px;padding-bottom:2px;
}
.tabs button{
  font:inherit;font-size:.8rem;color:var(--ink);background:#ffffff;
  border:1px solid #cbd5e1;border-radius:8px;padding:6px 10px;min-height:34px;
  cursor:pointer;white-space:nowrap;font-weight:700;touch-action:manipulation;
}
.tabs button.on{background:var(--acc);border-color:var(--acc);color:#ffffff}
h3{margin:0 0 8px;font-size:.96rem;font-weight:800}
.chk{
  display:flex;gap:8px;align-items:flex-start;padding:7px 9px;
  border:1px solid #e2e8f0;border-radius:9px;margin-bottom:5px;cursor:pointer;background:#f8fafc;
  touch-action:manipulation;
}
.chk input{width:17px;height:17px;margin-top:2px;accent-color:var(--acc);flex:none}
.chk.y{background:var(--okbg);border-color:#86efac}
.chk span b{display:block;font-size:.84rem}
.chk small{display:block;color:var(--mut);margin-top:1px;font-size:.77rem;line-height:1.3}
.meter{height:8px;background:#e2e8f0;border-radius:99px;overflow:hidden;margin:6px 0}
.meter i{display:block;height:100%;width:0;background:var(--ok);transition:width .3s}
.res{font-weight:700;font-size:.83rem;margin:4px 0 8px}
.tl{position:relative;margin-left:8px;padding-left:15px;border-left:2px solid #cbd5e1}
.ev{position:relative;margin-bottom:9px;cursor:pointer;touch-action:manipulation}
.ev:before{
  content:"";position:absolute;left:-22px;top:4px;width:11px;height:11px;
  border-radius:50%;background:#ffffff;border:2.5px solid #94a3b8;
}
.ev.past:before{background:var(--ok);border-color:var(--ok)}
.ev.next:before{border-color:var(--warn);background:var(--warn)}
.ev .d{font-size:.74rem;color:var(--mut);font-weight:700}
.ev .t{font-weight:700;font-size:.85rem}
.ev .x{
  display:none;margin-top:4px;padding:7px 9px;background:#f1f5f9;
  border-radius:8px;font-size:.81rem;line-height:1.35;
}
.ev.open .x{display:block}
.pill{
  display:inline-block;font-size:.68rem;padding:1px 6px;border-radius:99px;
  background:var(--acc2);color:var(--acc);margin-left:5px;font-weight:700;
}
label{display:block;font-size:.79rem;color:var(--mut);margin:6px 0 3px;font-weight:700}
input[type=date],select{
  font:inherit;font-size:.86rem;width:100%;padding:7px 9px;min-height:38px;
  border-radius:8px;border:1px solid #cbd5e1;background:#ffffff;color:var(--ink);
}
.big{font-size:1.1rem;font-weight:800;margin:8px 0 6px}
.row{display:flex;gap:7px;margin:6px 0;flex-wrap:wrap}
.row>div{flex:1;min-width:120px;background:#f1f5f9;border-radius:9px;padding:8px 10px}
.row small{color:var(--mut);display:block;font-size:.72rem}
.stp{border:1px solid #e2e8f0;border-radius:9px;margin-bottom:5px;overflow:hidden;background:#f8fafc}
.stp>div:first-child{
  display:flex;gap:8px;align-items:center;padding:8px 10px;min-height:38px;
  cursor:pointer;font-weight:700;font-size:.84rem;touch-action:manipulation;
}
.n{
  flex:none;width:21px;height:21px;border-radius:50%;background:var(--acc);color:#fff;
  display:grid;place-items:center;font-size:.75rem;font-weight:800;
}
.stp .x{display:none;padding:0 10px 8px 39px;font-size:.81rem;line-height:1.36}
.stp.open .x{display:block}
.note{color:var(--mut);font-size:.7rem;margin:3px 2px 0;line-height:1.3}
</style>
</head>
<body>
<div class="w">
  <div class="card top" id="hd">
    <svg class="g" viewBox="0 0 150 130" aria-label="Guía">
      <path d="M25 130 Q25 100 75 100 Q125 100 125 130Z" fill="var(--uni)"/>
      <path d="M62 100 L75 118 L88 100Z" fill="#fff"/>
      <circle cx="75" cy="64" r="34" fill="var(--skin)"/>
      <path d="M38 54 Q40 22 75 20 Q110 22 112 54Z" fill="var(--uni)"/>
      <rect x="34" y="50" width="82" height="9" rx="4" fill="#12263f"/><rect x="68" y="30" width="14" height="10" rx="2" fill="#f5c542"/>
      <circle cx="61" cy="66" r="3.4" fill="#222"/><circle cx="89" cy="66" r="3.4" fill="#222"/>
      <ellipse class="mouth" cx="75" cy="86" rx="8" ry="4" fill="#8a2f2f"/>
    </svg>
    <div class="bub">
      <b>Guía:</b><span id="say"></span><br>
      <button class="snd" id="snd">🔊 Escuchar</button>
    </div>
  </div>
  <div class="tabs" id="tabs"></div>
  <div id="view"></div>
  <p class="note">Referencia informativa (Ley 21.659, Ley 21.825 y SPD). Trámites solo en segprivada.minsegpublica.gob.cl con ClaveÚnica.</p>
</div>
<script>
var REQ=[
["Ser mayor de edad","Tener 18 años cumplidos."],
["Enseñanza media completa o equivalente","Certificado de estudios del Ministerio de Educación."],
["Salud física y psíquica compatible","Certificado médico y psicológico (cursos suelen pedir máx. 6 meses)."],
["Sin condenas por crimen o simple delito","Certificado de antecedentes (cursos suelen pedir máx. 30 días)."],
["Sin condenas por violencia intrafamiliar","Requisito general del artículo 46."],
["Entender y comunicarse en castellano","Requisito general del artículo 46."],
["Situación militar al día, cuando corresponda","Aplica a quienes deban acreditarla."],
["Residencia definitiva, si eres extranjero","Requerida para trabajar en seguridad privada."],
["Aprobar curso y examen de capacitación","Necesario para ejercer como guardia (artículo 50)."]
];
var EV=[
["2024-03-21","Publicación Ley 21.659","Publicada en el Diario Oficial; reúne la normativa de seguridad privada en un solo cuerpo legal."],
["2025-05-27","Publicación del Reglamento","Decreto 209; la ley entra en vigencia 6 meses después del último reglamento."],
["2025-11-28","Entrada en vigencia","Comienza a regir el nuevo marco y la gestión en la Plataforma de Seguridad Privada."],
["2026-05-15","Ley 21.825 (ampliación de plazos)","Amplía a 18 meses desde la vigencia el plazo para estudios de seguridad y prórroga de autorizaciones anteriores.","mayo de 2026"],
["2027-05-28","Referencia 18 meses","18 meses desde el 28-nov-2025. Confirma siempre tu fecha exacta en la plataforma oficial."]
];
var STP=[
["Reúne requisitos y certificados","Pide con anticipación antecedentes y certificados de salud para evitar vencimientos."],
["Elige curso autorizado","Verifica que el organismo esté autorizado por la SPD antes de pagar."],
["Aprueba curso y examen","Rinde y aprueba las instancias exigidas para tu función."],
["Ingresa con ClaveÚnica","Accede únicamente a segprivada.minsegpublica.gob.cl; nunca compartas tu clave."],
["Sube documentos y guarda folio","Adjunta respaldo legible, envía la solicitud y guarda comprobantes."],
["Porta tu credencial","Vigencia referencial: 4 años guardias / 2 años vigilantes privados. Úsala en servicio."],
["Renueva a tiempo","Realiza el perfeccionamiento antes del vencimiento sin esperar al último día."]
];
var NAR={
req:"Marca los requisitos que ya cumples y toca cada ítem para ver su detalle.",
fec:"Toca cada hito para ver su resumen. Verde: ya ocurrió; naranjo: próximo hito.",
cal:"Selecciona el rol y la fecha de autorización para estimar el vencimiento.",
tra:"Toca cada paso para ver qué considerar en el trámite."
};
var M=[
  {id:"req",n:"✅ Requisitos",r:rReq},
  {id:"fec",n:"📅 Fechas",r:rFec},
  {id:"cal",n:"🧮 Vencimiento",r:rCal},
  {id:"tra",n:"🪪 Trámite",r:rTra}
];
var $=function(x){return document.getElementById(x)},cur="req",ck={};
function F(d){return new Date(d+"T12:00:00")}
function fmt(d){return d.toLocaleDateString("es-CL",{day:"numeric",month:"short",year:"numeric"})}
function rReq(v){
  var k=Object.keys(ck).filter(function(x){return ck[x]}).length,t=REQ.length;
  v.innerHTML='<div class="card"><h3>Checklist de requisitos</h3><div class="meter"><i style="width:'+(k/t*100)+'%"></i></div><div class="res">'+k+' de '+t+' listos'+(k==t?" · Todo marcado":"")+'</div>'+
  REQ.map(function(q,i){
    return'<label class="chk'+(ck[i]?" y":"")+'"><input type="checkbox" data-i="'+i+'"'+(ck[i]?" checked":"")+'><span><b>'+q[0]+'</b><small>'+q[1]+'</small></span></label>';
  }).join("")+'</div>';
  v.querySelectorAll("input").forEach(function(e){
    e.onchange=function(){ck[e.dataset.i]=e.checked;rReq(v)};
  });
}
function rFec(v){
  var h=new Date(),nx=false;
  v.innerHTML='<div class="card"><h3>Hitos clave</h3><div class="tl">'+EV.map(function(e){
    var d=F(e[0]),p=d<=h,c=p?"past":(!nx?"next":"");
    if(!p&&!nx)nx=true;
    var dias=Math.round((d-h)/864e5),tag=p?"":'<span class="pill">en '+dias+' d</span>';
    return'<div class="ev '+c+'"><div class="d">'+(e[3]||fmt(d))+tag+'</div><div class="t">'+e[1]+'</div><div class="x">'+e[2]+'</div></div>';
  }).join("")+'</div></div>';
  v.querySelectorAll(".ev").forEach(function(e){
    e.onclick=function(){e.classList.toggle("open")};
  });
}
function rCal(v){
  v.innerHTML='<div class="card"><h3>Estimador de vigencia</h3><label>Función</label><select id="tp"><option value="4">Guardia / portero / nochero / rondín (4 años)</option><option value="2">Vigilante privado (2 años)</option></select><label>Fecha de autorización</label><input type="date" id="fd"><div id="out"></div></div>';
  function go(){
    var f=$("fd").value,o=$("out");
    if(!f){o.innerHTML='<p class="note">Ingresa una fecha para calcular.</p>';return}
    var d=F(f);
    d.setFullYear(d.getFullYear()+ +$("tp").value);
    var a=new Date(d);a.setMonth(a.getMonth()-3);
    var dias=Math.round((d-new Date())/864e5);
    o.innerHTML='<div class="big">Vence: '+fmt(d)+'</div><div class="row"><div><small>Días restantes</small><b>'+(dias<0?"Vencida ("+(-dias)+" d)":dias+" días")+'</b></div><div><small>Sugerencia perfeccionamiento</small><b>'+fmt(a)+'</b></div></div><p class="note">Referencia orientativa (3 meses antes). Verifica tu vigencia real en la plataforma oficial.</p>';
  }
  $("fd").onchange=go;$("tp").onchange=go;go();
}
function rTra(v){
  v.innerHTML='<div class="card"><h3>Flujo general del trámite</h3>'+STP.map(function(s,i){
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
    u.lang=v?v.lang:"es-CL";if(v)u.voice=v;u.rate=0.98;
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


def render_requisitos_fechas(height: int = 470) -> None:
  """Muestra el módulo compacto de requisitos, fechas, vencimiento y trámite."""
  st.markdown(
      '<div class="panel-titulo">📋 Requisitos, Fechas y Vigencia</div>',
      unsafe_allow_html=True,
  )
  components.html(_REQUISITOS_FECHAS_HTML, height=height, scrolling=True)