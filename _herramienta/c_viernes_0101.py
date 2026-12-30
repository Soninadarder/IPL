import sys; sys.path.insert(0, "/home/claude/insta")
from carrusel import render, doodle as d

# Carrusel vie 1-1-2027 · 5 propósitos para acompañar a los hijos con la IA (para compartir con las familias)
N = "#1D2B4F"; T = "#D9734E"; M = "#E8B04B"; S = "#7FA37A"; V = "#8C6BB1"; R = "#B5524A"
MARCA = '<div class="marca" style="left:70px;bottom:56px">@ipl.iaeducacion</div>'
MARCA_C = '<div class="marca" style="left:70px;bottom:56px;color:#F6EFE3">@ipl.iaeducacion</div>'
s = []

s.append((f'''
<div class="abs num" style="right:40px;top:40px;font-size:300px;color:{M};opacity:.9;transform:rotate(4deg)">2027</div>
<div class="abs mano" style="left:84px;top:380px;font-size:62px;color:{T};transform:rotate(-3deg)">para compartir con las familias</div>
<div class="abs" style="left:76px;top:480px;font-size:132px;font-weight:700;line-height:.95;letter-spacing:-.03em">5 propósitos<br>con IA <span class="fosfo">en casa</span></div>
<div class="abs" style="left:90px;top:780px">{d.sub(T, 460, 10)}</div>
<div class="abs" style="left:80px;top:860px;font-size:48px;font-weight:500;line-height:1.3;max-width:620px">Sencillos, sin miedo y sin perder lo importante</div>
<div class="posit" style="right:80px;bottom:150px;width:340px;transform:rotate(4deg)"><div class="cinta" style="top:-26px;left:80px;transform:rotate(-6deg)"></div><span class="mano" style="font-size:52px;line-height:1.05">desliza 👉</span></div>
{MARCA}''', "#F6EFE3"))

s.append((f'''
<div class="abs num" style="left:60px;top:60px;font-size:420px;color:{S};opacity:.85">1</div>
<div class="abs" style="left:330px;top:150px;font-size:110px;font-weight:700;line-height:1;max-width:680px">Probadla juntos</div>
<div class="abs" style="left:84px;top:560px;font-size:46px;line-height:1.4;max-width:880px">Que os explique algo del cole, que invente un cuento con vuestros nombres… y comentad lo que sale.</div>
<div class="abs mano" style="left:90px;top:900px;font-size:68px;color:{S};transform:rotate(-2deg)">lo que se usa en familia<br>se usa mejor</div>
{MARCA}''', "#EAF0E4"))

s.append((f'''
<div class="abs" style="left:0;top:0;width:1080px;height:1350px;background:{N}"></div>
<div class="abs mano" style="left:80px;top:100px;font-size:72px;color:{M};transform:rotate(-2deg)">2 ·</div>
<div class="abs" style="left:80px;top:200px;font-size:112px;font-weight:700;line-height:1;color:#F6EFE3;max-width:900px">Buscad sus errores</div>
<div class="abs" style="left:84px;top:470px;font-size:46px;line-height:1.45;color:#F6EFE3;max-width:900px">Preguntadle cosas que sabéis bien: vuestro pueblo, vuestro deporte. Y a cazar fallos.</div>
<div class="posit" style="left:150px;top:820px;width:780px;background:#F2C4B8;transform:rotate(-2.5deg)"><div class="cinta" style="top:-24px;right:90px;transform:rotate(5deg)"></div><span style="font-size:58px;font-weight:700;line-height:1.2">No todo lo que suena bien es verdad.</span></div>
{MARCA_C}''', N))

s.append((f'''
<div class="abs" style="left:80px;top:110px;font-size:54px;font-weight:500;color:{T}">3 · en los deberes</div>
<div class="abs" style="left:80px;top:200px;font-size:120px;font-weight:700;line-height:1;max-width:900px;transform:rotate(-1.5deg)">Primero piensas <span class="fosfo">tú</span></div>
<div class="abs" style="left:110px;top:520px;width:860px;background:#fff;box-shadow:0 10px 24px rgba(0,0,0,.12);transform:rotate(1.2deg);padding:44px 50px">
<div class="mano" style="font-size:54px;line-height:1.35">1. Lo intento con mi cabeza.<br>2. Si me atasco, pido que me lo <u>explique</u>.<br>3. Nunca que me lo haga.</div></div>
{MARCA}''', "#F3E6D3"))

s.append((f'''
<div class="abs num" style="right:60px;top:40px;font-size:420px;color:{V};opacity:.8">4</div>
<div class="abs" style="left:80px;top:300px;font-size:104px;font-weight:700;line-height:1.02;max-width:760px">Nada de datos personales</div>
<div class="abs" style="left:84px;top:580px;font-size:46px;line-height:1.5;max-width:880px">Ni nombre completo, ni dirección, ni el cole, ni fotos de la familia.</div>
<div class="abs mano" style="left:90px;top:880px;font-size:68px;color:{V};transform:rotate(-2deg)">las cosas del corazón<br>se hablan con personas 💛</div>
{MARCA}''', "#EFE9F5"))

s.append((f'''
<div class="abs" style="left:0;top:0;width:1080px;height:1350px;background:{R}"></div>
<div class="abs mano" style="left:84px;top:120px;font-size:64px;color:#FFE680;transform:rotate(-2deg)">5 · el más importante</div>
<div class="abs" style="left:80px;top:240px;font-size:124px;font-weight:700;line-height:1;color:#F6EFE3;max-width:900px">Más conversación, no menos</div>
<div class="abs" style="left:84px;top:660px;font-size:46px;line-height:1.45;color:#F6EFE3;max-width:880px">Una cena sin pantallas a la semana. Un paseo el domingo. Una pregunta de verdad al volver del cole.</div>
<div class="posit" style="left:160px;top:970px;width:760px;transform:rotate(-2deg)"><span style="font-size:60px;font-weight:700;line-height:1.15">Educar sigue siendo cosa de personas.</span></div>
{MARCA_C}''', R))

s.append((f'''
<div class="abs" style="left:80px;top:130px;font-size:82px;font-weight:700;line-height:1.05;max-width:920px">Elegid <span class="fosfo">uno solo</span> y pegadlo en la nevera.</div>
<div class="abs" style="left:84px;top:420px;font-size:46px;line-height:1.4;max-width:880px">¿Eres docente? Cabe en una nota para las familias de tu clase. Compártelo.</div>
<div class="abs mano" style="left:84px;top:650px;font-size:58px;color:{S};line-height:1.1;transform:rotate(-1.5deg)">¡Feliz 2027! ✨</div>
<div class="abs mano" style="left:90px;top:880px;font-size:76px;line-height:1;color:{N};transform:rotate(-2deg)">Artículo completo en el blog<br>· enlace en la bio ·</div>
<div class="abs" style="left:100px;top:1090px">{d.sub(T, 600, 10)}</div>
{MARCA}''', "#F6EFE3"))

render(s, sys.argv[1])
