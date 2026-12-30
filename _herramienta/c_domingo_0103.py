import sys; sys.path.insert(0, "/home/claude/insta")
from carrusel import render, doodle as d

# Carrusel dom 3-1-2027 · Prompt para preparar la primera semana de enero
N = "#1D2B4F"; T = "#D9734E"; M = "#E8B04B"; S = "#7FA37A"; V = "#8C6BB1"; R = "#B5524A"
MARCA = '<div class="marca" style="left:70px;bottom:56px">@ipl.iaeducacion</div>'
s = []

s.append((f'''
<div class="abs" style="left:0;top:0;width:1080px;height:1350px;background:{S}"></div>
<div class="abs mano" style="left:84px;top:120px;font-size:64px;color:#FFE680;transform:rotate(-3deg)">cópialo tal cual 📋</div>
<div class="abs" style="left:76px;top:250px;font-size:132px;font-weight:700;line-height:.95;letter-spacing:-.03em;color:#F6EFE3">La vuelta<br>preparada en<br>20 minutos</div>
<div class="abs" style="left:80px;top:730px;font-size:52px;font-weight:500;line-height:1.3;color:#F6EFE3;max-width:880px">El prompt de mi primera semana de enero</div>
<div class="posit" style="right:80px;bottom:150px;width:380px;transform:rotate(4deg)"><div class="cinta" style="top:-26px;left:90px;transform:rotate(-6deg)"></div><span class="mano" style="font-size:50px;line-height:1.05">guárdalo para<br>esta tarde 👉</span></div>
<div class="marca" style="left:70px;bottom:56px;color:#F6EFE3">@ipl.iaeducacion</div>''', S))

s.append((f'''
<div class="abs num" style="right:50px;top:40px;font-size:420px;color:{T};opacity:.85">!</div>
<div class="abs" style="left:80px;top:230px;font-size:104px;font-weight:700;line-height:1;max-width:760px">Antes de pegarlo</div>
<div class="abs" style="left:84px;top:520px;font-size:48px;line-height:1.5;max-width:880px">✂️ Quita nombres y apellidos.<br>✂️ Nada de informes ni diagnósticos.<br>✍️ Escribe 3 líneas sobre tu grupo.</div>
<div class="abs mano" style="left:90px;top:920px;font-size:66px;color:{T};transform:rotate(-2deg)">Tu grupo real, no uno inventado.</div>
<div class="abs" style="left:100px;top:1040px">{d.sub(T, 520, 9)}</div>
{MARCA}''', "#F3E6D3"))

s.append((f'''
<div class="abs mano" style="left:80px;top:80px;font-size:60px;color:{S};transform:rotate(-2deg)">el prompt · 1/2</div>
<div class="abs" style="left:70px;top:200px;width:940px;background:#fff;box-shadow:0 12px 28px rgba(0,0,0,.13);transform:rotate(-.8deg);padding:54px 56px;font-size:46px;line-height:1.45">
Soy docente de <span class="fosfo">[curso]</span> de <span class="fosfo">[materia]</span>.<br><br>
El primer trimestre terminó así: <span class="fosfo">[3 líneas: qué se logró, qué falta y cómo está el grupo]</span>.</div>
<div class="cinta" style="top:170px;left:440px;transform:rotate(-3deg)"></div>
<div class="abs" style="left:720px;top:960px">{d.flecha(N, 170, 20)}</div>
<div class="abs mano" style="left:90px;top:970px;font-size:56px;color:{T};transform:rotate(-2deg)">sigue en la siguiente</div>
{MARCA}''', "#EAF0E4"))

s.append((f'''
<div class="abs mano" style="left:80px;top:80px;font-size:60px;color:{S};transform:rotate(-2deg)">el prompt · 2/2</div>
<div class="abs" style="left:70px;top:190px;width:940px;background:#fff;box-shadow:0 12px 28px rgba(0,0,0,.13);transform:rotate(.7deg);padding:50px 56px;font-size:43px;line-height:1.42">
Prepárame la primera semana de enero:<br>
· 1 actividad de reenganche para el primer día,<br>
· un repaso breve de lo que falta,<br>
· y una idea para cuidar la convivencia del grupo.<br><br>
Sesiones de <span class="fosfo">[X]</span> minutos. Sin nombres de alumnos.</div>
<div class="cinta" style="top:160px;left:120px;transform:rotate(4deg)"></div>
<div class="abs mano" style="left:90px;top:1000px;font-size:58px;color:{R};transform:rotate(-2deg)">luego eliges tú qué se queda ☕</div>
{MARCA}''', "#EAF0E4"))

s.append((f'''
<div class="abs" style="left:0;top:0;width:1080px;height:1350px;background:{N}"></div>
<div class="abs" style="left:80px;top:130px;font-size:96px;font-weight:700;line-height:1.02;color:#F6EFE3;max-width:900px">Por qué funciona</div>
<div class="abs" style="left:84px;top:370px;font-size:50px;line-height:1.6;color:#F6EFE3;max-width:900px">✅ Parte de cómo acabó tu grupo.<br>✅ Reenganche, repaso y convivencia.<br>✅ Sin datos de alumnos.</div>
<div class="posit" style="left:160px;top:830px;width:760px;transform:rotate(-2deg)"><span style="font-size:58px;font-weight:700;line-height:1.15">El lunes entras<br><span class="mano" style="font-size:66px;color:{T}">con un plan y con calma.</span></span></div>
<div class="marca" style="left:70px;bottom:56px;color:#F6EFE3">@ipl.iaeducacion</div>''', N))

s.append((f'''
<div class="abs num" style="right:60px;top:60px;font-size:260px;color:{M};opacity:.9">💬</div>
<div class="abs" style="left:80px;top:300px;font-size:104px;font-weight:700;line-height:1.05;max-width:900px;transform:rotate(-1deg)">Comenta<br><span class="fosfo">PROMPT</span></div>
<div class="abs" style="left:84px;top:560px;font-size:50px;line-height:1.4;max-width:880px">y te lo mando por privado en texto para copiar.</div>
<div class="abs mano" style="left:90px;top:780px;font-size:70px;color:{S};transform:rotate(-2deg)">📌 Guárdalo y pásalo<br>a tu claustro</div>
<div class="abs mano" style="left:90px;top:1040px;font-size:54px;color:{N};transform:rotate(-1deg)">¡feliz vuelta! 🎒</div>
{MARCA}''', "#F8E3D6"))

render(s, sys.argv[1])
