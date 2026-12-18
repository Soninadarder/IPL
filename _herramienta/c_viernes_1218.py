import sys; sys.path.insert(0, "/home/claude/insta")
from carrusel import render, doodle as d

# Carrusel vie 18-12 · Rúbricas con IA
N = "#1D2B4F"; T = "#D9734E"; M = "#E8B04B"; S = "#7FA37A"; V = "#8C6BB1"; R = "#B5524A"
MARCA = '<div class="marca" style="left:70px;bottom:56px">@ipl.iaeducacion</div>'
MARCA_C = '<div class="marca" style="left:70px;bottom:56px;color:#F6EFE3">@ipl.iaeducacion</div>'
s = []

# 1 portada
s.append((f'''
<div class="abs mano" style="left:84px;top:110px;font-size:62px;color:{T};transform:rotate(-3deg)">«la tengo, pero no la uso»</div>
<div class="abs" style="left:76px;top:240px;font-size:160px;font-weight:700;line-height:.92;letter-spacing:-.03em">Rúbricas<br>con <span class="fosfo">IA</span></div>
<div class="abs" style="left:90px;top:580px">{d.sub(T, 420, 10)}</div>
<div class="abs" style="left:80px;top:680px;font-size:54px;font-weight:500;line-height:1.25;max-width:880px">5 claves para crear una<br>que de verdad uses en clase</div>
<div class="posit" style="right:80px;bottom:150px;width:360px;transform:rotate(4deg)"><div class="cinta" style="top:-26px;left:80px;transform:rotate(-6deg)"></div><span class="mano" style="font-size:52px;line-height:1.05">desliza<br>y guárdalo 👉</span></div>
<div class="abs" style="left:90px;top:1030px">{d.garabato(N, 200)}</div>
{MARCA}''', "#F6EFE3"))

# 2 clave 1 · tarea
s.append((f'''
<div class="abs num" style="right:40px;top:20px;font-size:520px;color:{M};opacity:.9">1</div>
<div class="abs" style="left:80px;top:280px;font-size:108px;font-weight:700;line-height:1;max-width:720px;letter-spacing:-.02em">La tarea, no la plantilla</div>
<div class="abs" style="left:84px;top:560px;font-size:46px;line-height:1.38;max-width:860px">Dos líneas antes de abrir la IA: qué van a hacer tus alumnos y qué quieres comprobar.</div>
<div class="abs mano" style="left:90px;top:860px;font-size:62px;color:{T};transform:rotate(-2deg)">«exposición oral de 3 minutos,<br>4.º de Primaria»</div>
<div class="abs" style="left:100px;top:1060px">{d.sub(T, 520, 9)}</div>
{MARCA}''', "#F3E6D3"))

# 3 clave 2 · oscuro
s.append((f'''
<div class="abs" style="left:0;top:0;width:1080px;height:1350px;background:{N}"></div>
<div class="abs mano" style="left:80px;top:100px;font-size:72px;color:{M};transform:rotate(-2deg)">2 ·</div>
<div class="abs" style="left:80px;top:190px;font-size:104px;font-weight:700;line-height:1.02;color:#F6EFE3;max-width:900px">Pocos criterios, pocos niveles</div>
<div class="abs" style="left:84px;top:520px;font-size:44px;line-height:1.45;color:#F6EFE3;max-width:900px">Pídeselo así a la IA, porque si no, te hace una tabla enorme que nadie usa.</div>
<div class="posit" style="left:150px;top:820px;width:780px;background:#F2C4B8;transform:rotate(-2.5deg)"><div class="cinta" style="top:-24px;right:90px;transform:rotate(5deg)"></div><span style="font-size:60px;font-weight:700;line-height:1.2">3-5 criterios.<br>3-4 niveles.<br><span class="mano" style="font-size:58px">cabe en media página</span></span></div>
{MARCA_C}''', N))

# 4 clave 3 · descriptores
s.append((f'''
<div class="abs" style="left:80px;top:100px;font-size:54px;font-weight:500;color:{S}">3 · que se pueda ver</div>
<div class="abs" style="left:80px;top:190px;font-size:96px;font-weight:700;line-height:1.02;max-width:900px;transform:rotate(-1deg)">Descriptores que se observan</div>
<div class="abs" style="left:110px;top:470px;width:860px;background:#fff;box-shadow:0 10px 24px rgba(0,0,0,.12);transform:rotate(1.2deg);padding:40px 50px">
<div style="font-size:42px;line-height:1.4;color:#8a8a8a;text-decoration:line-through">✗ «Buena organización de las ideas»</div>
<div class="mano" style="font-size:52px;line-height:1.3;margin-top:24px">✔ «Tiene introducción, dos ideas con un ejemplo cada una y una conclusión»</div></div>
<div class="abs" style="left:84px;top:1010px;font-size:44px;line-height:1.4;max-width:900px">Fuera <span class="fosfo">«adecuado»</span>, «correcto» y «bastante».</div>
{MARCA}''', "#EAF0E4"))

# 5 clave 4 · versión alumno
s.append((f'''
<div class="abs num" style="left:60px;top:60px;font-size:300px;color:{V};opacity:.8">4</div>
<div class="abs" style="left:290px;top:110px;font-size:88px;font-weight:700;line-height:1.02;max-width:720px">Una versión para el alumno</div>
<div class="abs" style="left:84px;top:460px;font-size:46px;line-height:1.4;max-width:900px">En primera persona. Se la das antes de empezar y se autoevalúan.</div>
<div class="posit" style="left:120px;top:720px;width:820px;transform:rotate(-2deg)"><div class="cinta" style="top:-24px;left:300px;transform:rotate(-4deg)"></div><span class="mano" style="font-size:60px;line-height:1.25">☐ Mi exposición empieza<br>&nbsp;&nbsp;&nbsp;&nbsp;con algo que engancha.<br>☐ Hablo mirando a la clase.</span></div>
<div class="abs" style="right:90px;top:1120px">{d.estrella(M, 90)}</div>
{MARCA}''', "#F6EFE3"))

# 6 clave 5 · prueba
s.append((f'''
<div class="abs" style="left:0;top:0;width:1080px;height:430px;background:{M};opacity:.55"></div>
<div class="abs" style="left:80px;top:90px;font-size:50px;font-weight:500">5 · antes de estrenarla</div>
<div class="abs" style="left:80px;top:170px;font-size:104px;font-weight:700;line-height:1;max-width:920px;transform:rotate(-1deg)">Pruébala con un trabajo real</div>
<div class="abs" style="left:84px;top:520px;font-size:46px;line-height:1.45;max-width:900px">Dos o tres trabajos del curso pasado, <b>sin nombres</b>. ¿Separa bien uno flojo de uno muy bueno?</div>
<div class="abs mano" style="left:90px;top:820px;font-size:66px;color:{R};transform:rotate(-2deg)">Si todo cae en el medio,<br>ajusta los descriptores.</div>
<div class="abs" style="left:100px;top:1040px">{d.sub(R, 560, 9)}</div>
{MARCA}''', "#F8E3D6"))

# 7 final
s.append((f'''
<div class="abs" style="left:80px;top:130px;font-size:80px;font-weight:700;line-height:1.05;max-width:920px">Para empezar mañana: <span class="fosfo">una sola tarea</span> de enero.</div>
<div class="abs" style="left:84px;top:420px;font-size:44px;line-height:1.4;max-width:880px">4 criterios, 3 niveles y la versión para el alumno. El domingo te dejo el prompt exacto.</div>
<div class="abs mano" style="left:84px;top:660px;font-size:56px;color:{S};line-height:1.1;max-width:900px;transform:rotate(-1.5deg)">y después, a descansar 🎄</div>
<div class="abs mano" style="left:90px;top:900px;font-size:76px;line-height:1;color:{N};transform:rotate(-2deg)">Artículo completo en el blog<br>· enlace en la bio ·</div>
<div class="abs" style="left:100px;top:1100px">{d.sub(T, 600, 10)}</div>
{MARCA}''', "#F6EFE3"))

render(s, sys.argv[1])
