import sys; sys.path.insert(0, "/home/claude/insta")
from carrusel import render, doodle as d

N = "#1D2B4F"; T = "#D9734E"; M = "#E8B04B"; S = "#7FA37A"; V = "#8C6BB1"
MARCA = '<div class="marca" style="left:70px;bottom:56px">@ipl.iaeducacion</div>'
s = []

# 1 portada
s.append((f'''
<div class="abs mano" style="left:84px;top:110px;font-size:62px;color:{T};transform:rotate(-3deg)">ha suspendido… ¿y ahora qué?</div>
<div class="abs" style="left:76px;top:230px;font-size:150px;font-weight:700;line-height:.92;letter-spacing:-.03em">Del suspenso<br>al <span class="fosfo">plan</span></div>
<div class="abs" style="left:90px;top:560px">{d.sub(T, 460, 10)}</div>
<div class="abs" style="left:80px;top:660px;font-size:54px;font-weight:500;line-height:1.25;max-width:880px">5 claves para preparar con IA<br>el refuerzo de enero</div>
<div class="posit" style="right:80px;bottom:150px;width:360px;transform:rotate(4deg)"><div class="cinta" style="top:-26px;left:80px;transform:rotate(-6deg)"></div><span class="mano" style="font-size:52px;line-height:1.05">desliza<br>y guárdalo 👉</span></div>
<div class="abs" style="left:90px;top:1000px">{d.garabato(N, 200)}</div>
{MARCA}''', "#F6EFE3"))

# 2 clave 1
s.append((f'''
<div class="abs num" style="right:40px;top:20px;font-size:520px;color:{M};opacity:.9">1</div>
<div class="abs" style="left:80px;top:290px;font-size:108px;font-weight:700;line-height:1;max-width:720px;letter-spacing:-.02em">Criterios, no la nota</div>
<div class="abs" style="left:84px;top:560px;font-size:46px;line-height:1.38;max-width:860px">Un 3,5 no dice qué reforzar. Apunta dos listas: lo que falla y lo que ya domina. Sin nombres.</div>
<div class="abs mano" style="left:90px;top:880px;font-size:64px;color:{T};transform:rotate(-2deg)">«alumno de 1.º ESO, n.º 14»<br>y nada más.</div>
<div class="abs" style="left:100px;top:1060px">{d.sub(T, 520, 9)}</div>
{MARCA}''', "#F3E6D3"))

# 3 clave 2 oscuro
s.append((f'''
<div class="abs" style="left:0;top:0;width:1080px;height:1350px;background:{N}"></div>
<div class="abs mano" style="left:80px;top:100px;font-size:72px;color:{M};transform:rotate(-2deg)">2 ·</div>
<div class="abs" style="left:80px;top:190px;font-size:100px;font-weight:700;line-height:1.02;color:#F6EFE3;max-width:900px">Agrupa necesidades, no alumnos</div>
<div class="abs" style="left:84px;top:540px;font-size:44px;line-height:1.45;color:#F6EFE3;max-width:900px">Seis suspensos suelen compartir dos o tres dificultades. Pídele a la IA que los agrupe.</div>
<div class="posit" style="left:150px;top:860px;width:780px;background:#F2C4B8;transform:rotate(-2.5deg)"><div class="cinta" style="top:-24px;right:90px;transform:rotate(5deg)"></div><span style="font-size:54px;font-weight:700;line-height:1.2">3 planes en vez de 6.<br>Y trabajo en grupo.</span></div>
<div class="marca" style="left:70px;bottom:56px;color:#F6EFE3">@ipl.iaeducacion</div>''', N))

# 4 clave 3
s.append((f'''
<div class="abs" style="left:80px;top:110px;font-size:54px;font-weight:500;color:{S}">3 · pocas metas</div>
<div class="abs" style="left:80px;top:200px;font-size:96px;font-weight:700;line-height:1.02;max-width:900px;transform:rotate(-1deg)">Tres como mucho. Escritas para él.</div>
<div class="abs" style="left:110px;top:500px;width:860px;background:#fff;box-shadow:0 10px 24px rgba(0,0,0,.12);transform:rotate(1.2deg);padding:44px 50px">
<div class="mano" style="font-size:54px;line-height:1.35">✔ Sé leer un problema y subrayar los datos.<br>✔ Sé explicar qué me piden.</div></div>
<div class="abs" style="left:84px;top:960px;font-size:46px;line-height:1.4;max-width:900px">Cuando entiende su meta, deja de sentir que tiene que <span class="fosfo">«aprobarlo todo»</span>.</div>
{MARCA}''', "#EAF0E4"))

# 5 clave 4
s.append((f'''
<div class="abs num" style="left:60px;top:60px;font-size:300px;color:{V};opacity:.8">4</div>
<div class="abs" style="left:290px;top:120px;font-size:88px;font-weight:700;line-height:1.02;max-width:720px">Actividades de 15 minutos</div>
<div class="abs" style="left:84px;top:470px;font-size:46px;line-height:1.4;max-width:900px">Dos o tres por meta, de más fácil a más difícil. La IA te las da en un minuto.</div>
<div class="posit" style="left:120px;top:760px;width:820px;transform:rotate(-2deg)"><div class="cinta" style="top:-24px;left:300px;transform:rotate(-4deg)"></div><span style="font-size:58px;font-weight:700;line-height:1.15">La IA propone.<br><span class="mano" style="font-size:72px;color:{T}">Tú eliges cuáles se quedan.</span></span></div>
{MARCA}''', "#F6EFE3"))

# 6 clave 5
s.append((f'''
<div class="abs" style="left:80px;top:100px;font-size:50px;font-weight:500">5 · que no se olvide</div>
<div class="abs" style="left:80px;top:180px;font-size:104px;font-weight:700;line-height:1;max-width:900px;transform:rotate(-1deg)">Fechas y una señal clara</div>
<div class="abs" style="left:110px;top:470px;width:860px;background:#fff;box-shadow:0 10px 24px rgba(0,0,0,.12);transform:rotate(-1deg);padding:46px 50px;font-size:44px;line-height:1.6">
📅 Revisión: 2.ª y 4.ª semana de enero<br>🎯 Señal: «resuelve 3 problemas<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;de dos pasos sin ayuda»</div>
<div class="abs mano" style="left:90px;top:900px;font-size:66px;color:{T};transform:rotate(-2deg)">Así sabe cuándo ha avanzado.<br>Y tú también.</div>
<div class="abs" style="right:90px;top:1090px">{d.estrella(M, 90)}</div>
{MARCA}''', "#F8E3D6"))

# 7 final
s.append((f'''
<div class="abs" style="left:80px;top:130px;font-size:80px;font-weight:700;line-height:1.05;max-width:920px">Para empezar mañana: <span class="fosfo">un solo alumno</span>.</div>
<div class="abs" style="left:84px;top:400px;font-size:44px;line-height:1.4;max-width:880px">Lo que falla + dos cosas que hace bien → plan de 4 semanas. El domingo te dejo el prompt exacto.</div>
<div class="abs mano" style="left:84px;top:660px;font-size:54px;color:{S};line-height:1.1;max-width:900px;transform:rotate(-1.5deg)">Familias: un plan de refuerzo es una buena noticia, no un castigo 💛</div>
<div class="abs mano" style="left:90px;top:920px;font-size:76px;line-height:1;color:{N};transform:rotate(-2deg)">Artículo completo en el blog<br>· enlace en la bio ·</div>
<div class="abs" style="left:100px;top:1100px">{d.sub(T, 600, 10)}</div>
{MARCA}''', "#F6EFE3"))

render(s, sys.argv[1])
