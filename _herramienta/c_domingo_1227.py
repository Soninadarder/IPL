import sys; sys.path.insert(0, "/home/claude/insta")
from carrusel import render, doodle as d

# Carrusel dom 27-12 · 5 preguntas para hacer balance del trimestre (plantilla)
N = "#1D2B4F"; T = "#D9734E"; M = "#E8B04B"; S = "#7FA37A"; V = "#8C6BB1"; R = "#B5524A"
MARCA = '<div class="marca" style="left:70px;bottom:56px">@ipl.iaeducacion</div>'
MARCA_C = '<div class="marca" style="left:70px;bottom:56px;color:#F6EFE3">@ipl.iaeducacion</div>'
s = []

def pregunta(n, texto, nota, fondo, color, rot, extra=""):
    return (f'''
<div class="abs num" style="right:50px;top:40px;font-size:420px;color:{color};opacity:.85">{n}</div>
<div class="abs mano" style="left:84px;top:120px;font-size:58px;color:{color};transform:rotate(-2deg)">pregunta {n} de 5</div>
<div class="abs" style="left:80px;top:400px;font-size:96px;font-weight:700;line-height:1.04;max-width:900px;transform:rotate({rot}deg)">{texto}</div>
<div class="abs" style="left:110px;top:900px;width:860px;height:230px;background:#fff;box-shadow:0 10px 24px rgba(0,0,0,.1);transform:rotate({-rot}deg);
background-image:repeating-linear-gradient(transparent 0 66px,rgba(29,43,79,.18) 66px 68px);padding:20px 40px">
<span class="mano" style="font-size:50px;color:#9a9a9a">{nota}</span></div>
{extra}{MARCA}''', fondo)

# 1 portada
s.append((f'''
<div class="abs" style="left:0;top:0;width:1080px;height:1350px;background:{N}"></div>
<div class="abs mano" style="left:84px;top:130px;font-size:64px;color:{M};transform:rotate(-3deg)">con un café, sin prisa ☕</div>
<div class="abs" style="left:76px;top:260px;font-size:150px;font-weight:700;line-height:.93;letter-spacing:-.03em;color:#F6EFE3">5 preguntas<br>para cerrar<br>el trimestre</div>
<div class="abs" style="left:90px;top:760px">{d.sub(M, 460, 10)}</div>
<div class="posit" style="right:80px;bottom:150px;width:390px;transform:rotate(4deg)"><div class="cinta" style="top:-26px;left:90px;transform:rotate(-6deg)"></div><span class="mano" style="font-size:50px;line-height:1.05">guárdalo y<br>contéstalas 👉</span></div>
{MARCA_C}''', N))

s.append(pregunta(1, "¿Qué ha funcionado mejor en clase, y por qué?", "lo que repetiría…", "#F6EFE3", T, -1))
s.append(pregunta(2, "¿Qué alumno me ha sorprendido? ¿Qué hice distinto?", "sin nombres, solo para ti", "#EAF0E4", S, 1))
s.append(pregunta(3, "¿Qué tarea me robó más tiempo? ¿Me ayudaría la IA?", "corregir, informes, comentarios…", "#F3E6D3", "#C08A1E", -1.5,
                  f'<div class="abs" style="left:640px;top:1180px">{d.estrella(T, 80)}</div>'))
s.append(pregunta(4, "¿Qué quiero dejar de hacer en enero?", "lo más difícil de contestar", "#EFE9F5", V, 1.2))

# 6 pregunta 5 (oscuro, más personal)
s.append((f'''
<div class="abs" style="left:0;top:0;width:1080px;height:1350px;background:{R}"></div>
<div class="abs mano" style="left:84px;top:120px;font-size:58px;color:#FFE680;transform:rotate(-2deg)">pregunta 5 de 5</div>
<div class="abs" style="left:80px;top:300px;font-size:110px;font-weight:700;line-height:1.02;color:#F6EFE3;max-width:900px">¿Qué me llevo <span style="color:#FFE680">para mí</span>, no para el aula?</div>
<div class="posit" style="left:150px;top:850px;width:780px;transform:rotate(-2.5deg)"><div class="cinta" style="top:-24px;right:90px;transform:rotate(5deg)"></div><span class="mano" style="font-size:58px;line-height:1.2">Detrás de cada docente<br>hay una persona 💛</span></div>
{MARCA_C}''', R))

# 7 cierre
s.append((f'''
<div class="abs" style="left:80px;top:150px;font-size:96px;font-weight:700;line-height:1.02;max-width:920px;transform:rotate(-1deg)">Contéstalas <span class="fosfo">antes de volver</span>.</div>
<div class="abs" style="left:84px;top:430px;font-size:48px;line-height:1.4;max-width:880px">En papel, en el móvil o en voz alta con un compañero. Cinco minutos bastan.</div>
<div class="abs mano" style="left:90px;top:700px;font-size:70px;color:{S};transform:rotate(-2deg)">📌 Guárdalo y pásalo<br>a tu claustro</div>
<div class="abs mano" style="left:90px;top:980px;font-size:54px;color:{N};max-width:880px;transform:rotate(-1deg)">más ideas cada semana en @ipl.iaeducacion</div>
<div class="abs" style="left:100px;top:1160px">{d.sub(T, 560, 9)}</div>
{MARCA}''', "#F8E3D6"))

render(s, sys.argv[1])
