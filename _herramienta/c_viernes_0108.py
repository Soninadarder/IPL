import sys; sys.path.insert(0, "/home/claude/insta")
from carrusel import render, doodle as d

# Carrusel vie 8-1-2027 · Feedback con IA
N = "#1D2B4F"; T = "#D9734E"; M = "#E8B04B"; S = "#7FA37A"; V = "#8C6BB1"; R = "#B5524A"
MARCA = '<div class="marca" style="left:70px;bottom:56px">@ipl.iaeducacion</div>'
MARCA_C = '<div class="marca" style="left:70px;bottom:56px;color:#F6EFE3">@ipl.iaeducacion</div>'
s = []

s.append((f'''
<div class="abs mano" style="left:84px;top:110px;font-size:62px;color:{R};transform:rotate(-3deg)">mira la nota… y a la mochila</div>
<div class="abs" style="left:76px;top:230px;font-size:150px;font-weight:700;line-height:.92;letter-spacing:-.03em">Feedback<br>que se <span class="fosfo">usa</span></div>
<div class="abs" style="left:90px;top:570px">{d.sub(R, 440, 10)}</div>
<div class="abs" style="left:80px;top:670px;font-size:54px;font-weight:500;line-height:1.25;max-width:880px">5 claves para dar con IA comentarios<br>que tus alumnos lean</div>
<div class="posit" style="right:80px;bottom:150px;width:360px;transform:rotate(4deg)"><div class="cinta" style="top:-26px;left:80px;transform:rotate(-6deg)"></div><span class="mano" style="font-size:52px;line-height:1.05">desliza<br>y guárdalo 👉</span></div>
<div class="abs" style="left:90px;top:1030px">{d.garabato(N, 200)}</div>
{MARCA}''', "#F6EFE3"))

s.append((f'''
<div class="abs num" style="right:40px;top:20px;font-size:520px;color:{M};opacity:.9">1</div>
<div class="abs" style="left:80px;top:290px;font-size:116px;font-weight:700;line-height:1;max-width:720px;letter-spacing:-.02em">Dos cosas, no diez</div>
<div class="abs" style="left:84px;top:560px;font-size:46px;line-height:1.38;max-width:860px">Un punto fuerte y un paso siguiente. Con diez errores, no sabe por dónde empezar.</div>
<div class="abs mano" style="left:90px;top:860px;font-size:64px;color:{T};transform:rotate(-2deg)">la IA propone,<br>tú eliges cuál se queda</div>
<div class="abs" style="left:100px;top:1060px">{d.sub(T, 520, 9)}</div>
{MARCA}''', "#F3E6D3"))

s.append((f'''
<div class="abs" style="left:0;top:0;width:1080px;height:1350px;background:{N}"></div>
<div class="abs mano" style="left:80px;top:100px;font-size:72px;color:{M};transform:rotate(-2deg)">2 ·</div>
<div class="abs" style="left:80px;top:190px;font-size:104px;font-weight:700;line-height:1.02;color:#F6EFE3;max-width:900px">Tus notas primero</div>
<div class="abs" style="left:84px;top:420px;font-size:44px;line-height:1.45;color:#F6EFE3;max-width:900px">La IA no ha leído el trabajo. Tú sí. Dos o tres palabras por alumno bastan.</div>
<div class="posit" style="left:150px;top:760px;width:780px;background:#F2C4B8;transform:rotate(-2.5deg)"><div class="cinta" style="top:-24px;right:90px;transform:rotate(5deg)"></div><span class="mano" style="font-size:58px;line-height:1.25">n.º 7: buen ejemplo inicial,<br>conclusión repite la intro</span></div>
{MARCA_C}''', N))

s.append((f'''
<div class="abs" style="left:80px;top:100px;font-size:54px;font-weight:500;color:{S}">3 · en segunda persona</div>
<div class="abs" style="left:80px;top:190px;font-size:100px;font-weight:700;line-height:1.02;max-width:900px;transform:rotate(-1deg)">Habla al alumno, no a la nota</div>
<div class="abs" style="left:110px;top:500px;width:860px;background:#fff;box-shadow:0 10px 24px rgba(0,0,0,.12);transform:rotate(1.2deg);padding:40px 50px">
<div style="font-size:42px;line-height:1.4;color:#8a8a8a;text-decoration:line-through">✗ «Buen trabajo, revisa la conclusión»</div>
<div class="mano" style="font-size:50px;line-height:1.3;margin-top:24px">✔ «Tu ejemplo del principio engancha. Ahora haz que la conclusión diga algo nuevo.»</div></div>
{MARCA}''', "#EAF0E4"))

s.append((f'''
<div class="abs num" style="left:60px;top:60px;font-size:300px;color:{V};opacity:.8">4</div>
<div class="abs" style="left:290px;top:110px;font-size:88px;font-weight:700;line-height:1.02;max-width:720px">Que pida una respuesta</div>
<div class="abs" style="left:84px;top:470px;font-size:46px;line-height:1.4;max-width:900px">Cada comentario acaba con una minitarea. Diez minutos de clase para hacerla.</div>
<div class="posit" style="left:120px;top:740px;width:820px;transform:rotate(-2deg)"><div class="cinta" style="top:-24px;left:300px;transform:rotate(-4deg)"></div><span style="font-size:56px;font-weight:700;line-height:1.15">Si no se usa,<br><span class="mano" style="font-size:70px;color:{T}">no es feedback: es un adorno.</span></span></div>
{MARCA}''', "#F6EFE3"))

s.append((f'''
<div class="abs" style="left:0;top:0;width:1080px;height:430px;background:{T};opacity:.45"></div>
<div class="abs" style="left:80px;top:90px;font-size:50px;font-weight:500">5 · como siempre</div>
<div class="abs" style="left:80px;top:170px;font-size:104px;font-weight:700;line-height:1;max-width:920px;transform:rotate(-1deg)">Sin nombres. Y lo firmas tú.</div>
<div class="abs" style="left:84px;top:520px;font-size:46px;line-height:1.45;max-width:900px">Números de lista, nada de datos personales. Y lees cada comentario antes de entregarlo.</div>
<div class="abs mano" style="left:90px;top:820px;font-size:66px;color:{R};transform:rotate(-2deg)">Si no lo dirías en clase,<br>no lo firmes.</div>
<div class="abs" style="left:100px;top:1040px">{d.sub(R, 560, 9)}</div>
{MARCA}''', "#F8E3D6"))

s.append((f'''
<div class="abs" style="left:80px;top:130px;font-size:80px;font-weight:700;line-height:1.05;max-width:920px">Para empezar mañana: <span class="fosfo">la próxima tarea</span> que corrijas.</div>
<div class="abs" style="left:84px;top:420px;font-size:44px;line-height:1.4;max-width:880px">Punto fuerte + paso siguiente + minitarea. El domingo te dejo el prompt exacto.</div>
<div class="abs mano" style="left:84px;top:650px;font-size:54px;color:{S};line-height:1.1;max-width:900px;transform:rotate(-1.5deg)">verás la diferencia en la siguiente entrega</div>
<div class="abs mano" style="left:90px;top:900px;font-size:76px;line-height:1;color:{N};transform:rotate(-2deg)">Artículo completo en el blog<br>· enlace en la bio ·</div>
<div class="abs" style="left:100px;top:1100px">{d.sub(T, 600, 10)}</div>
{MARCA}''', "#F6EFE3"))

render(s, sys.argv[1])
