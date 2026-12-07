import streamlit as st
import streamlit.components.v1 as components

_CAPSULA_HTML = r"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Ley 21.659 explicada por un guardia</title>
<style>
:root{
  --ink:#090d16;
  --mut:#475569;
  --acc:#1e3a5f;
  --acc2:#e0f2fe;
  --line:#cbd5e1;
  --sky:#dbeafe;
  --uni:#1e3a5f;
  --skin:#f1c9a5;
}
*{box-sizing:border-box}
html,body{
  margin:0;
  padding:0;
  background:transparent;
  color:var(--ink);
  font-family:'Inter',system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;
  -webkit-text-size-adjust:100%;
}
.capsula-wrap{
  width:100%;
  margin:0 auto;
}
.stage{
  background:linear-gradient(145deg,#ffffff 0%,#f3f8fe 100%);
  border:1.5px solid #93c5fd;
  border-left:5px solid #0284c7;
  border-radius:14px;
  overflow:hidden;
  box-shadow:0 4px 12px rgba(15,23,42,0.06);
}
.scene{
  display:grid;
  grid-template-columns:124px 1fr;
  gap:12px;
  padding:13px;
  min-height:196px;
  align-items:center;
}
@media (max-width:600px){
  .scene{
    grid-template-columns:86px 1fr;
    gap:10px;
    padding:11px;
    min-height:148px;
  }
  .guard{
    max-width:86px;
  }
}
.guard{
  width:100%;
  background:var(--sky);
  border:1px solid #93c5fd;
  border-radius:12px;
  display:block;
}
.mouth{transform-origin:75px 86px}
.talking .mouth{animation:talk .28s infinite alternate}
.talking .guard-body{animation:bob 1.2s ease-in-out infinite}
@keyframes talk{from{transform:scaleY(.3)}to{transform:scaleY(1.4)}}
@keyframes bob{50%{transform:translateY(-2px)}}
h3{
  margin:0 0 5px;
  font-size:1.05rem;
  font-weight:800;
  color:var(--ink);
}
ul{
  margin:0;
  padding-left:1.05rem;
  color:var(--ink);
}
li{
  margin:3px 0;
  font-size:0.86rem;
  line-height:1.34;
}
.tag{
  display:inline-block;
  background:var(--acc2);
  color:var(--acc);
  border:1px solid #7dd3fc;
  font-size:0.7rem;
  font-weight:800;
  padding:2px 8px;
  border-radius:999px;
  margin-bottom:5px;
}
.fade{animation:fade .28s ease}
@keyframes fade{from{opacity:0;transform:translateY(3px)}to{opacity:1;transform:translateY(0)}}
.sub{
  background:#0f172a;
  color:#f8fafc;
  padding:9px 12px;
  font-size:0.84rem;
  line-height:1.38;
  min-height:54px;
}
.bar{
  height:5px;
  background:var(--line);
}
.bar i{
  display:block;
  height:100%;
  width:0;
  background:#0284c7;
  transition:width .3s ease;
}
.ctl{
  display:flex;
  gap:6px;
  align-items:center;
  padding:8px 10px;
  flex-wrap:wrap;
  background:#f8fafc;
}
button{
  font:inherit;
  font-size:0.82rem;
  font-weight:700;
  border:1.5px solid #93c5fd;
  background:#ffffff;
  color:var(--ink);
  border-radius:9px;
  padding:7px 10px;
  min-height:38px;
  cursor:pointer;
  touch-action:manipulation;
}
button:hover{
  background:#e0f2fe;
}
button.p{
  background:#1e3a5f;
  color:#ffffff;
  border-color:#1e3a5f;
}
button.p:hover{
  background:#0f4c81;
}
@media (max-width:600px){
  h3{font-size:0.98rem}
  li{font-size:0.82rem}
  .sub{font-size:0.8rem;padding:8px 10px}
  button{min-height:42px;padding:7px 11px;font-size:0.82rem}
}
.cnt{
  margin-left:auto;
  color:var(--mut);
  font-size:0.78rem;
  font-weight:700;
}
.note{
  color:var(--mut);
  font-size:0.72rem;
  margin:5px 2px 0;
  line-height:1.3;
}
</style>
</head>
<body>
<div class="capsula-wrap">
  <div class="stage" id="stage">
    <div class="scene">
      <svg class="guard" viewBox="0 0 150 170" aria-label="Guardia de seguridad">
        <g class="guard-body">
          <path d="M25 170 Q25 112 75 112 Q125 112 125 170Z" fill="var(--uni)"/>
          <path d="M62 112 L75 135 L88 112Z" fill="#fff"/>
          <rect x="96" y="128" width="16" height="19" rx="3" fill="#f5c542"/>
          <circle cx="75" cy="72" r="34" fill="var(--skin)"/>
          <path d="M38 62 Q40 30 75 28 Q110 30 112 62Z" fill="var(--uni)"/>
          <rect x="34" y="58" width="82" height="9" rx="4" fill="#12263f"/>
          <rect x="68" y="38" width="14" height="10" rx="2" fill="#f5c542"/>
          <circle cx="61" cy="73" r="3.4" fill="#222"/><circle cx="89" cy="73" r="3.4" fill="#222"/>
          <path d="M55 66 Q61 63 67 66M83 66 Q89 63 95 66" stroke="#4a3526" stroke-width="2" fill="none" stroke-linecap="round"/>
          <ellipse class="mouth" cx="75" cy="86" rx="8" ry="4" fill="#8a2f2f"/>
        </g>
      </svg>
      <div id="txt"></div>
    </div>
    <div class="sub" id="sub">Presiona «▶ Escuchar» para iniciar la explicación con voz y subtítulos.</div>
    <div class="bar"><i id="pg"></i></div>
    <div class="ctl">
      <button class="p" id="play">▶ Escuchar</button>
      <button id="prev" aria-label="Anterior">⏮</button>
      <button id="next" aria-label="Siguiente">⏭</button>
      <button id="mute">🔊 Voz activa</button>
      <span class="cnt" id="cnt"></span>
    </div>
  </div>
  <p class="note">Cápsula informativa sobre Ley N° 21.659. Verifica siempre en fuentes oficiales (SPD y bcn.cl).</p>
</div>
<script>
var S=[
{t:"Bienvenida",tag:"Introducción",b:["Ley 21.659 de Seguridad Privada","Explicada por un guardia"],
 v:"Hola, soy Adrián. Hoy te explico, de forma simple, la Ley 21.659 de Seguridad Privada: sus puntos clave, cómo tramitar de forma segura y las preguntas más frecuentes."},
{t:"¿Qué es la ley?",tag:"Puntos clave",b:["Publicada el 21 de marzo de 2024","Vigente desde el 28 de noviembre de 2025","Reúne toda la regulación en un solo cuerpo legal","Preventiva y complementaria a la seguridad pública"],
 v:"La ley se publicó el 21 de marzo de 2024 y entró en vigencia el 28 de noviembre de 2025. Reúne en un solo cuerpo legal toda la regulación de la seguridad privada. Su rol es preventivo y complementario de la seguridad pública, es decir, apoyamos, no reemplazamos a Carabineros ni a la Policía de Investigaciones."},
{t:"Lo que cambia",tag:"Puntos clave",b:["Enfoque en la gestión del riesgo","Estudios y planes de seguridad","Supervisión de la Subsecretaría de Prevención del Delito","Plataforma informática, registro y capacitación"],
 v:"¿Qué cambia? Primero, se trabaja con gestión del riesgo: las instituciones deben hacer estudios y planes de seguridad. Segundo, hay más supervisión del Estado, a cargo de la Subsecretaría de Prevención del Delito. Tercero, todo se gestiona en una plataforma informática con un registro de seguridad privada. Y cuarto, la capacitación del personal es una exigencia clave."},
{t:"¿A quiénes afecta?",tag:"Puntos clave",b:["Vigilantes privados y guardias de seguridad","Nocheros, porteros y rondines","Empresas de seguridad y capacitadoras","Organización de eventos masivos"],
 v:"La ley alcanza a vigilantes privados, guardias de seguridad, nocheros, porteros y rondines, también a las empresas de seguridad, a los capacitadores y a la organización de eventos masivos, que tiene su propio reglamento."},
{t:"Tramitación segura",tag:"Paso a paso",b:["1. Entra solo al sitio oficial del gobierno","2. Ingresa con tu Clave Única","3. Reúne y carga tus documentos","4. Envía tu solicitud y guarda comprobantes"],
 v:"Para tramitar tu autorización y tu credencial, sigue estos pasos. Uno: entra solo por los sitios oficiales del gobierno. Dos: ingresa con tu Clave Única. Tres: reúne y carga tus documentos. Cuatro: envía tu solicitud. Y cinco: guarda siempre tus comprobantes y tu número de solicitud."},
{t:"Ojo con las estafas",tag:"Seguridad",b:["Nunca compartas tu Clave Única","No pagues a intermediarios por acelerar trámites","Desconfía de enlaces por mensajes o redes","Verifica que el dominio sea .gob.cl"],
 v:"Atención con las estafas. Tu Clave Única es personal: nunca se la des a nadie. No pagues a intermediarios que prometen acelerar el trámite. Desconfía de links que lleguen por mensajes, y revisa que la dirección termine en punto gob punto cl."},
{t:"Credencial vigente",tag:"Preguntas frecuentes",b:["¿Mi credencial antigua sigue sirviendo?","Revisa plazos transitorios y prórrogas vigentes"],
 v:"Pregunta frecuente: ¿mi credencial antigua sigue sirviendo? La ley contempla prórrogas transitorias para autorizaciones anteriores, ampliadas por la Ley 21.825 a dieciocho meses. Revisa tu fecha exacta en la plataforma oficial y no esperes al último día."},
{t:"Fiscalización y cursos",tag:"Preguntas frecuentes",b:["Fiscalización estatal y SPD","Capacitación en entidades autorizadas"],
 v:"La fiscalización corresponde a la autoridad competente y la SPD regula y acredita. La capacitación debe hacerse en entidades autorizadas: confirma siempre el reconocimiento oficial antes de pagar."},
{t:"Cierre",tag:"Resumen",b:["Ley vigente desde noviembre de 2025","Trámite solo por canales oficiales","Cuida tu Clave Única y respalda tus gestiones"],
 v:"En resumen: la ley ya está vigente, tramita solo por canales oficiales, cuida tu Clave Única y consulta siempre las fuentes oficiales. Gracias por escucharme, y trabaja siempre con seguridad."}
];
var i=0,on=false,mute=false,tm=null,$=function(x){return document.getElementById(x)};
var st=$("stage"),synth=window.speechSynthesis,voice=null;
function pickVoice(){
  try{
    if(!synth)return;
    var v=synth.getVoices()||[];
    voice=v.find(function(x){return /es[-_]CL/i.test(x.lang)})||v.find(function(x){return /^es/i.test(x.lang)})||null;
  }catch(e){}
}
if(synth){pickVoice();if("onvoiceschanged" in synth)synth.onvoiceschanged=pickVoice}
function render(){
  var s=S[i];
  $("txt").innerHTML='<div class="fade"><span class="tag">'+s.tag+'</span><h3>'+s.t+'</h3><ul>'+s.b.map(function(x){return"<li>"+x+"</li>"}).join("")+'</ul></div>';
  $("sub").textContent=s.v;
  $("pg").style.width=((i+1)/S.length*100)+"%";
  $("cnt").textContent=(i+1)+" / "+S.length;
}
function stop(){
  clearTimeout(tm);
  try{synth&&synth.cancel()}catch(e){}
  st.classList.remove("talking");
}
function go(n){
  stop();
  i=Math.max(0,Math.min(S.length-1,n));
  render();
  if(on)say();
}
function done(){
  st.classList.remove("talking");
  if(!on)return;
  if(i<S.length-1){
    tm=setTimeout(function(){go(i+1)},650);
  }else{
    on=false;
    $("play").textContent="↺ Repetir";
  }
}
function say(){
  var s=S[i],ended=false;
  st.classList.add("talking");
  var dur=Math.max(3200,s.v.length*65);
  if(mute||!synth||typeof SpeechSynthesisUtterance==="undefined"){
    tm=setTimeout(done,dur);
    return;
  }
  try{
    pickVoice();
    var u=new SpeechSynthesisUtterance(s.v);
    u.lang=voice?voice.lang:"es-CL";
    if(voice)u.voice=voice;
    u.rate=0.96;
    u.onend=function(){if(!ended){ended=true;clearTimeout(tm);done()}};
    u.onerror=function(){if(!ended){ended=true;clearTimeout(tm);tm=setTimeout(done,dur)}};
    tm=setTimeout(function(){if(!ended){ended=true;try{synth.cancel()}catch(e){}done()}},dur*2.2+4500);
    synth.speak(u);
  }catch(e){
    tm=setTimeout(done,dur);
  }
}
$("play").onclick=function(){
  if(on){on=false;stop();this.textContent="▶ Continuar";return}
  if(this.textContent.indexOf("Repetir")>-1)i=0;
  on=true;
  this.textContent="⏸ Pausar";
  render();
  say();
};
$("prev").onclick=function(){go(i-1)};
$("next").onclick=function(){go(i+1)};
$("mute").onclick=function(){
  mute=!mute;
  this.textContent=mute?"🔇 Solo texto":"🔊 Voz activa";
  if(on)go(i);
};
render();
</script>
</body>
</html>
"""


def render_capsula_video(height: int = 430) -> None:
  """Muestra la cápsula interactiva visible y lista para presionar y escuchar en móvil o escritorio."""
  st.markdown('<div class="panel-titulo">🎬 Cápsula de Voz — Ley N° 21.659</div>', unsafe_allow_html=True)
  components.html(_CAPSULA_HTML, height=height, scrolling=True)