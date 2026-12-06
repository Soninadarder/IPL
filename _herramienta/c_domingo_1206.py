import sys; import pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from carrusel import render, doodle as d

N = "#1D2B4F"; T = "#D9734E"; M = "#E8B04B"; S = "#7FA37A"
MARCA = '<div class="marca" style="left:70px;bottom:56px">@ipl.iaeducacion</div>'
s = []

s.append((f'''
<div class="abs" style="left:0;top:0;width:1080px;height:1350px;background:{N}"></div>
<div class="abs mano" style="left:84px;top:110px;font-size:66px;color:{M};transform:rotate(-3deg)">regalo de domingo 🎁</div>
<div class="abs" style="left:76px;top:230px;font-size:128px;font-weight:700;line-height:.94;color:#F6EFE3;letter-spacing:-.02em">Que tus alumnos se evalúen</div>
<div class="abs" style="left:80px;top:760px;font-size:52px;line-height:1.3;color:#F6EFE3;max-width:900px">Un prompt para crear su <span class="fosfo" style="color:{N}">autoevaluación</span> de fin de trimestre</div>
<div class="posit" style="right:80px;bottom:150px;width:340px;transform:rotate(4deg)"><div class="cinta" style="top:-26px;left:70px;transform:rotate(-6deg)"></div><span class="mano" style="font-size:52px;line-height:1.05">cópialo<br>y guárdalo 👉</span></div>
<div class="marca" style="left:70px;bottom:56px;color:#F6EFE3">@ipl.iaeducacion</div>''', N))

s.append((f'''
<div class="abs" style="left:80px;top:120px;font-size:96px;font-weight:700;line-height:1;max-width:900px;transform:rotate(-1.5deg)">¿Por qué antes de las notas?</div>
<div class="abs" style="left:90px;top:470px">{d.sub(T, 560, 12)}</div>
<div class="abs" style="left:84px;top:560px;font-size:48px;line-height:1.45;max-width:880px">Porque si el alumno se mira primero a sí mismo, la nota deja de ser una sorpresa y se convierte en una conversación.</div>
<div class="abs mano" style="left:90px;top:980px;font-size:68px;color:{T};transform:rotate(-2deg)">y aprende a mirarse con verdad 💛</div>
{MARCA}''', "#F6EFE3"))

prompt = ("Actúa como docente de <b>[curso y materia]</b>. Crea una autoevaluación de fin de trimestre para mis alumnos "
          "con <b>6 preguntas</b>: 2 sobre lo que han aprendido, 2 sobre su esfuerzo y hábitos, 1 sobre cómo han trabajado con los demás "
          "y 1 sobre qué quieren mejorar en enero. Lenguaje sencillo, en segunda persona, sin preguntas de sí o no. "
          "Añade una escala de 1 a 4 con caritas y un espacio para escribir.")
s.append((f'''
<div class="abs" style="left:80px;top:90px;font-size:54px;font-weight:700;color:{T}">El prompt ✍️</div>
<div class="abs" style="left:70px;top:190px;width:940px;background:#fff;box-shadow:0 12px 28px rgba(0,0,0,.14);transform:rotate(-.8deg);padding:54px 56px;font-size:43px;line-height:1.42">{prompt}</div>
<div class="cinta" style="top:170px;left:440px;transform:rotate(-4deg)"></div>
<div class="abs mano" style="left:90px;top:1100px;font-size:58px;color:{N};transform:rotate(-2deg)">cambia lo que va entre [corchetes]</div>
{MARCA}''', "#EAF0E4"))

s.append((f'''
<div class="abs num" style="right:50px;top:40px;font-size:380px;color:{M};opacity:.85">+</div>
<div class="abs" style="left:80px;top:150px;font-size:92px;font-weight:700;line-height:1;max-width:760px">Para que quede mejor, añade…</div>
<div class="abs" style="left:100px;top:500px;font-size:48px;line-height:1.75">
✔︎ «Para niños de 8 años» (o la edad)<br>✔︎ «Incluye un ejemplo de respuesta»<br>✔︎ «Que se pueda hacer en 15 minutos»<br>✔︎ «Versión para imprimir en un folio»</div>
<div class="abs mano" style="left:90px;top:1050px;font-size:62px;color:{S};transform:rotate(-2deg)">pídele cambios hasta que suene a ti</div>
{MARCA}''', "#F3E6D3"))

s.append((f'''
<div class="abs" style="left:80px;top:110px;font-size:54px;font-weight:500;color:{T}">ojo 👀</div>
<div class="abs" style="left:80px;top:200px;font-size:100px;font-weight:700;line-height:1;max-width:900px">Las respuestas no se las pases a la IA</div>
<div class="abs" style="left:84px;top:560px;font-size:46px;line-height:1.42;max-width:880px">Lo que escribe cada alumno es suyo. Léelo tú: ahí está lo que <span class="fosfo">ninguna nota cuenta</span>.</div>
<div class="posit" style="left:160px;top:880px;width:760px;background:#F2C4B8;transform:rotate(-2.5deg)"><span class="mano" style="font-size:56px;line-height:1.1">La IA prepara la hoja.<br>La conversación es tuya.</span></div>
{MARCA}''', "#F8E3D6"))

s.append((f'''
<div class="abs mano" style="left:84px;top:120px;font-size:64px;color:{T};transform:rotate(-2deg)">y en casa…</div>
<div class="abs" style="left:80px;top:220px;font-size:88px;font-weight:700;line-height:1.04;max-width:920px">Hazle 3 preguntas antes de ver el boletín</div>
<div class="abs" style="left:100px;top:560px;font-size:48px;line-height:1.75">
1 · ¿De qué estás orgulloso?<br>2 · ¿Qué te ha costado más?<br>3 · ¿Qué quieres cambiar en enero?</div>
<div class="abs" style="left:100px;top:960px">{d.sub(T, 520, 10)}</div>
<div class="abs" style="left:84px;top:1060px;font-size:42px;font-weight:500">📌 Guárdalo y compártelo con tu claustro</div>
{MARCA}''', "#F6EFE3"))

render(s, sys.argv[1])
