import sys; sys.path.insert(0, "/home/claude/insta")
from carrusel import render, doodle as d

# Carrusel dom 20-12 · El prompt de mis rúbricas
N = "#1D2B4F"; T = "#D9734E"; M = "#E8B04B"; S = "#7FA37A"; V = "#8C6BB1"; R = "#B5524A"
MARCA = '<div class="marca" style="left:70px;bottom:56px">@ipl.iaeducacion</div>'
s = []

# 1 portada (fondo teja)
s.append((f'''
<div class="abs" style="left:0;top:0;width:1080px;height:1350px;background:{R}"></div>
<div class="abs mano" style="left:84px;top:120px;font-size:64px;color:#FFE680;transform:rotate(-3deg)">cópialo tal cual 📋</div>
<div class="abs" style="left:76px;top:250px;font-size:140px;font-weight:700;line-height:.95;letter-spacing:-.03em;color:#F6EFE3">El prompt<br>de mis<br>rúbricas</div>
<div class="abs" style="left:80px;top:730px;font-size:52px;font-weight:500;line-height:1.3;color:#F6EFE3;max-width:880px">4 criterios · 3 niveles · y una versión para tus alumnos</div>
<div class="posit" style="right:80px;bottom:150px;width:380px;transform:rotate(4deg)"><div class="cinta" style="top:-26px;left:90px;transform:rotate(-6deg)"></div><span class="mano" style="font-size:50px;line-height:1.05">guárdalo para<br>enero 👉</span></div>
<div class="marca" style="left:70px;bottom:56px;color:#F6EFE3">@ipl.iaeducacion</div>''', R))

# 2 antes de pegarlo
s.append((f'''
<div class="abs" style="left:80px;top:120px;font-size:56px;font-weight:500;color:{S}">antes de nada</div>
<div class="abs" style="left:80px;top:200px;font-size:100px;font-weight:700;line-height:1.02;max-width:900px;transform:rotate(-1deg)">Ten a mano dos cosas</div>
<div class="posit" style="left:90px;top:500px;width:420px;transform:rotate(-3deg)"><div class="cinta" style="top:-24px;left:110px;transform:rotate(-4deg)"></div><span style="font-size:46px;font-weight:700;line-height:1.2">1. La tarea<br><span class="mano" style="font-size:46px;font-weight:400">en 2 líneas</span></span></div>
<div class="posit" style="left:560px;top:560px;width:420px;background:#CFE3C8;transform:rotate(2.5deg)"><div class="cinta" style="top:-24px;left:120px;transform:rotate(5deg)"></div><span style="font-size:46px;font-weight:700;line-height:1.2">2. Tus criterios<br><span class="mano" style="font-size:46px;font-weight:400">de la programación</span></span></div>
<div class="abs mano" style="left:90px;top:960px;font-size:62px;color:{T};transform:rotate(-2deg)">Y nada de nombres<br>ni datos de alumnos.</div>
<div class="abs" style="left:100px;top:1130px">{d.sub(T, 480, 9)}</div>
{MARCA}''', "#F6EFE3"))

# 3 prompt 1/2
s.append((f'''
<div class="abs mano" style="left:80px;top:80px;font-size:60px;color:{V};transform:rotate(-2deg)">el prompt · 1/2</div>
<div class="abs" style="left:70px;top:200px;width:940px;background:#fff;box-shadow:0 12px 28px rgba(0,0,0,.13);transform:rotate(-.8deg);padding:54px 56px;font-size:46px;line-height:1.45">
Actúa como docente de <span class="fosfo">[curso]</span> de <span class="fosfo">[materia]</span>.<br><br>
Mis alumnos van a hacer esta tarea: <span class="fosfo">[describe la tarea en 2 líneas]</span>.<br><br>
Quiero comprobar estos criterios: <span class="fosfo">[pega 3-5 criterios]</span>.</div>
<div class="cinta" style="top:170px;left:440px;transform:rotate(-3deg)"></div>
<div class="abs" style="left:720px;top:1030px">{d.flecha(N, 170, 20)}</div>
<div class="abs mano" style="left:90px;top:1040px;font-size:56px;color:{T};transform:rotate(-2deg)">sigue en la siguiente</div>
{MARCA}''', "#EFE9F5"))

# 4 prompt 2/2
s.append((f'''
<div class="abs mano" style="left:80px;top:80px;font-size:60px;color:{V};transform:rotate(-2deg)">el prompt · 2/2</div>
<div class="abs" style="left:70px;top:190px;width:940px;background:#fff;box-shadow:0 12px 28px rgba(0,0,0,.13);transform:rotate(.7deg);padding:50px 56px;font-size:42px;line-height:1.42">
Crea una rúbrica de 4 criterios y 3 niveles: <b>en proceso, conseguido y destacado</b>.<br><br>
Cada descriptor debe describir algo que se vea en el trabajo. No uses «adecuado», «correcto» ni «bastante».<br><br>
Después, haz una versión en primera persona para el alumnado, como lista de comprobación.</div>
<div class="cinta" style="top:160px;left:120px;transform:rotate(4deg)"></div>
<div class="abs mano" style="left:90px;top:1060px;font-size:58px;color:{R};transform:rotate(-2deg)">luego la lees tú, sin prisa ☕</div>
{MARCA}''', "#EFE9F5"))

# 5 por qué funciona
s.append((f'''
<div class="abs" style="left:0;top:0;width:1080px;height:1350px;background:{N}"></div>
<div class="abs" style="left:80px;top:130px;font-size:96px;font-weight:700;line-height:1.02;color:#F6EFE3;max-width:900px">Por qué funciona</div>
<div class="abs" style="left:84px;top:370px;font-size:50px;line-height:1.6;color:#F6EFE3;max-width:900px">✅ Parte de tu tarea real.<br>✅ Media página, no una sábana.<br>✅ Descriptores que se ven.<br>✅ Tus alumnos saben qué se espera.</div>
<div class="posit" style="left:160px;top:900px;width:760px;transform:rotate(-2deg)"><span style="font-size:58px;font-weight:700;line-height:1.15">La IA propone.<br><span class="mano" style="font-size:66px;color:{T}">El criterio es tuyo.</span></span></div>
<div class="marca" style="left:70px;bottom:56px;color:#F6EFE3">@ipl.iaeducacion</div>''', N))

# 6 cierre
s.append((f'''
<div class="abs num" style="right:60px;top:60px;font-size:260px;color:{M};opacity:.9">💬</div>
<div class="abs" style="left:80px;top:300px;font-size:104px;font-weight:700;line-height:1.05;max-width:900px;transform:rotate(-1deg)">Comenta<br><span class="fosfo">PROMPT</span></div>
<div class="abs" style="left:84px;top:560px;font-size:50px;line-height:1.4;max-width:880px">y te lo mando por privado en texto para copiar.</div>
<div class="abs mano" style="left:90px;top:780px;font-size:70px;color:{S};transform:rotate(-2deg)">📌 Guárdalo y pásalo<br>a tu claustro</div>
<div class="abs mano" style="left:90px;top:1040px;font-size:50px;color:{N};max-width:880px;transform:rotate(-1deg)">el porqué de cada paso, en el blog<br>· enlace en la bio ·</div>
{MARCA}''', "#F8E3D6"))

render(s, sys.argv[1])
