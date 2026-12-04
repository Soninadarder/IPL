import sys; sys.path.insert(0, "/home/claude/insta")
from carrusel import render, doodle as d

N = "#1D2B4F"; T = "#D9734E"; M = "#E8B04B"; S = "#7FA37A"; V = "#8C6BB1"
MARCA = '<div class="marca" style="left:70px;bottom:56px">@ipl.iaeducacion</div>'
s = []

# 1 portada
s.append((f'''
<div class="abs mano" style="left:84px;top:100px;font-size:62px;color:{T};transform:rotate(-3deg)">diciembre, juntas, café frío…</div>
<div class="abs" style="left:76px;top:210px;font-size:132px;font-weight:700;line-height:.93;letter-spacing:-.03em">La sesión<br>de evaluación<br><span class="fosfo">con IA</span></div>
<div class="abs" style="left:80px;top:720px;font-size:52px;font-weight:500;line-height:1.25;max-width:900px">5 claves para llegar preparada<br>y salir con un plan</div>
<div class="posit" style="right:80px;bottom:150px;width:340px;transform:rotate(4deg)"><div class="cinta" style="top:-26px;left:70px;transform:rotate(-6deg)"></div><span class="mano" style="font-size:52px;line-height:1.05">desliza<br>y guárdalo 👉</span></div>
<div class="abs" style="left:90px;top:1010px">{d.garabato(T, 200)}</div>
{MARCA}''', "#F6EFE3"))

# 2 clave 1
s.append((f'''
<div class="abs num" style="right:40px;top:20px;font-size:520px;color:{M};opacity:.9">1</div>
<div class="abs" style="left:80px;top:300px;font-size:110px;font-weight:700;line-height:1;max-width:720px;letter-spacing:-.02em">Datos sí. Nombres no.</div>
<div class="abs" style="left:84px;top:600px;font-size:46px;line-height:1.38;max-width:860px">Cambia cada nombre por su número de lista. Ni apellidos, ni informes, ni situaciones familiares.</div>
<div class="abs mano" style="left:90px;top:900px;font-size:62px;color:{T};transform:rotate(-2deg)">La IA no necesita saber quién es.<br>Tú sí.</div>
<div class="abs" style="left:100px;top:1050px">{d.sub(T, 520, 9)}</div>
{MARCA}''', "#F3E6D3"))

# 3 clave 2 oscuro
s.append((f'''
<div class="abs" style="left:0;top:0;width:1080px;height:1350px;background:{N}"></div>
<div class="abs mano" style="left:80px;top:100px;font-size:72px;color:{M};transform:rotate(-2deg)">2 ·</div>
<div class="abs" style="left:80px;top:190px;font-size:96px;font-weight:700;line-height:1.02;color:#F6EFE3;max-width:900px">Que te muestre patrones, no que juzgue</div>
<div class="abs" style="left:84px;top:560px;font-size:42px;line-height:1.45;color:#F6EFE3;max-width:900px">Materias con más suspensos · quién baja en varias a la vez · quién ha caído desde la evaluación inicial.</div>
<div class="posit" style="left:150px;top:900px;width:780px;background:#F2C4B8;transform:rotate(-2.5deg)"><div class="cinta" style="top:-24px;right:90px;transform:rotate(5deg)"></div><span style="font-size:52px;font-weight:700;line-height:1.2">La IA describe.<br>El equipo interpreta.</span></div>
<div class="marca" style="left:70px;bottom:56px;color:#F6EFE3">@ipl.iaeducacion</div>''', N))

# 4 clave 3
s.append((f'''
<div class="abs" style="left:80px;top:110px;font-size:54px;font-weight:500;color:{S}">3 · lo que no cuenta un número</div>
<div class="abs" style="left:100px;top:230px;font-size:240px;font-weight:700;line-height:1;transform:rotate(-3deg);color:{T}">4</div>
<div class="abs" style="left:20px;top:200px">{d.circ(T, 300, 300)}</div>
<div class="abs" style="left:400px;top:250px;font-size:52px;line-height:1.3;max-width:600px">¿Ha dejado de esforzarse… o llegó en octubre y está remontando?</div>
<div class="abs" style="left:84px;top:640px;font-size:46px;line-height:1.4;max-width:900px">El tutor apunta <b>una línea</b> de cada caso que preocupa: actitud, faltas, ánimo.</div>
<div class="abs mano" style="left:90px;top:960px;font-size:64px;line-height:1.05;transform:rotate(-2deg)">Esa línea no se la pasas a la IA.<br>Es la que convierte notas en personas.</div>
{MARCA}''', "#EAF0E4"))

# 5 clave 4
s.append((f'''
<div class="abs num" style="left:60px;top:60px;font-size:300px;color:{V};opacity:.8">4</div>
<div class="abs" style="left:290px;top:120px;font-size:86px;font-weight:700;line-height:1.02;max-width:720px">Lleva preguntas, no solo notas</div>
<div class="posit" style="left:80px;top:470px;width:440px;transform:rotate(-3deg)"><span class="mano" style="font-size:50px;line-height:1.05">«¿Por qué bajan los mismos en Mates y en Física?»</span></div>
<div class="posit" style="left:560px;top:540px;width:440px;background:#CFE3C6;transform:rotate(2.5deg)"><span class="mano" style="font-size:50px;line-height:1.05">«¿Qué funciona en la materia donde casi todos aprueban?»</span></div>
<div class="abs" style="left:84px;top:1010px;font-size:46px;line-height:1.35;max-width:900px">Buenas preguntas → <span class="fosfo">acuerdos, no quejas</span>.</div>
{MARCA}''', "#F6EFE3"))

# 6 clave 5
s.append((f'''
<div class="abs" style="left:80px;top:100px;font-size:50px;font-weight:500">5 · al salir de la sala</div>
<div class="abs" style="left:80px;top:180px;font-size:104px;font-weight:700;line-height:1;max-width:900px;transform:rotate(-1deg)">Un plan de 3 medidas</div>
<div class="abs" style="left:110px;top:470px;width:860px;background:#fff;box-shadow:0 10px 24px rgba(0,0,0,.12);transform:rotate(1.2deg);padding:46px 50px;font-size:44px;line-height:1.7">
☐ Qué vamos a hacer<br>☐ Quién se encarga<br>☐ Para cuándo</div>
<div class="abs mano" style="left:90px;top:960px;font-size:66px;color:{T};transform:rotate(-2deg)">Pocas medidas, pero que se cumplan.</div>
<div class="abs" style="right:90px;top:1080px">{d.estrella(M, 90)}</div>
{MARCA}''', "#F8E3D6"))

# 7 final
s.append((f'''
<div class="abs mano" style="left:84px;top:120px;font-size:60px;color:{T};transform:rotate(-2deg)">y si eres familia…</div>
<div class="abs" style="left:80px;top:220px;font-size:78px;font-weight:700;line-height:1.05;max-width:920px">En esa sala se habla de tu hijo con más cuidado del que imaginas.</div>
<div class="abs" style="left:84px;top:620px;font-size:44px;line-height:1.4;max-width:880px">Con el boletín: celebra lo conseguido, pregúntale cómo lo ha vivido y, si algo preocupa, pide tutoría.</div>
<div class="abs mano" style="left:90px;top:900px;font-size:76px;line-height:1;color:{N};transform:rotate(-2deg)">Artículo completo en el blog<br>· enlace en la bio ·</div>
<div class="abs" style="left:100px;top:1080px">{d.sub(T, 600, 10)}</div>
{MARCA}''', "#F6EFE3"))

render(s, sys.argv[1])
