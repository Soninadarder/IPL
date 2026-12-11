import sys; sys.path.insert(0, "/home/claude/insta")
from carrusel import render, doodle as d

N = "#1D2B4F"; T = "#D9734E"; M = "#E8B04B"; S = "#7FA37A"
MARCA = '<div class="marca" style="left:70px;bottom:56px">@ipl.iaeducacion</div>'
s = []

# 1 portada
s.append((f'''
<div class="abs" style="left:0;top:0;width:1080px;height:1350px;background:{N}"></div>
<div class="abs mano" style="left:84px;top:120px;font-size:64px;color:{M};transform:rotate(-3deg)">cópialo tal cual 📋</div>
<div class="abs" style="left:76px;top:250px;font-size:138px;font-weight:700;line-height:.95;letter-spacing:-.03em;color:#F6EFE3">El prompt<br>de mi plan<br>de refuerzo</div>
<div class="abs" style="left:80px;top:720px;font-size:52px;font-weight:500;line-height:1.3;color:#F6EFE3;max-width:880px">4 semanas · 3 metas · actividades de 15 minutos</div>
<div class="posit" style="right:80px;bottom:150px;width:380px;transform:rotate(4deg)"><div class="cinta" style="top:-26px;left:90px;transform:rotate(-6deg)"></div><span class="mano" style="font-size:50px;line-height:1.05">guárdalo para<br>la vuelta 👉</span></div>
<div class="marca" style="left:70px;bottom:56px;color:#F6EFE3">@ipl.iaeducacion</div>''', N))

# 2 antes de empezar
s.append((f'''
<div class="abs num" style="right:50px;top:40px;font-size:420px;color:{T};opacity:.85">!</div>
<div class="abs" style="left:80px;top:220px;font-size:104px;font-weight:700;line-height:1;max-width:760px">Antes de pegarlo</div>
<div class="abs" style="left:84px;top:520px;font-size:48px;line-height:1.5;max-width:880px">✂️ Quita nombres y apellidos.<br>✂️ Nada de informes ni diagnósticos.<br>✂️ Nada de lo que pasa en casa.</div>
<div class="abs mano" style="left:90px;top:920px;font-size:68px;color:{T};transform:rotate(-2deg)">Solo criterios. La persona<br>la conoces tú.</div>
<div class="abs" style="left:100px;top:1110px">{d.sub(T, 500, 9)}</div>
{MARCA}''', "#F3E6D3"))

# 3 el prompt (1/2)
s.append((f'''
<div class="abs mano" style="left:80px;top:80px;font-size:60px;color:{S};transform:rotate(-2deg)">el prompt · 1/2</div>
<div class="abs" style="left:70px;top:190px;width:940px;background:#fff;box-shadow:0 12px 28px rgba(0,0,0,.13);transform:rotate(-.8deg);padding:54px 56px;font-size:45px;line-height:1.42">
Actúa como docente de <span class="fosfo">[curso]</span> de <span class="fosfo">[materia]</span>.<br><br>
Un alumno (sin nombre) no ha superado estos criterios en la 1.ª evaluación: <span class="fosfo">[pega los criterios]</span>.<br><br>
Esto es lo que sí domina: <span class="fosfo">[2 o 3 cosas]</span>.</div>
<div class="cinta" style="top:160px;left:440px;transform:rotate(-3deg)"></div>
<div class="abs" style="left:720px;top:1020px">{d.flecha(N, 170, 20)}</div>
<div class="abs mano" style="left:90px;top:1030px;font-size:56px;color:{T};transform:rotate(-2deg)">sigue en la siguiente</div>
{MARCA}''', "#EAF0E4"))

# 4 el prompt (2/2)
s.append((f'''
<div class="abs mano" style="left:80px;top:80px;font-size:60px;color:{S};transform:rotate(-2deg)">el prompt · 2/2</div>
<div class="abs" style="left:70px;top:190px;width:940px;background:#fff;box-shadow:0 12px 28px rgba(0,0,0,.13);transform:rotate(.8deg);padding:50px 56px;font-size:42px;line-height:1.4">
Prepárame un plan de refuerzo de 4 semanas para enero:<br>
1) 3 metas para el alumno, en primera persona y con palabras de su edad.<br>
2) Para cada meta, 2 actividades de 15 minutos como mucho, de más fácil a más difícil.<br>
3) Una señal sencilla para saber que lo ha conseguido.<br>
No inventes datos del alumno ni pongas notas.</div>
<div class="cinta" style="top:160px;right:120px;transform:rotate(4deg)"></div>
{MARCA}''', "#EAF0E4"))

# 5 cómo usarlo
s.append((f'''
<div class="abs" style="left:80px;top:110px;font-size:96px;font-weight:700;line-height:1.02;max-width:900px;transform:rotate(-1deg)">Y después, <span class="fosfo">tú</span></div>
<div class="posit" style="left:80px;top:330px;width:440px;transform:rotate(-3deg)"><span class="mano" style="font-size:50px;line-height:1.08">Quita las actividades que no encajan con tu clase.</span></div>
<div class="posit" style="left:560px;top:400px;width:440px;background:#CFE3C6;transform:rotate(2.5deg)"><span class="mano" style="font-size:50px;line-height:1.08">Pon 2 fechas de revisión en enero.</span></div>
<div class="posit" style="left:250px;top:760px;width:580px;background:#F2C4B8;transform:rotate(-1.5deg)"><span class="mano" style="font-size:50px;line-height:1.08">Enséñale sus metas el primer día de clase.</span></div>
{MARCA}''', "#F6EFE3"))

# 6 final
s.append((f'''
<div class="abs" style="left:80px;top:170px;font-size:92px;font-weight:700;line-height:1.02;max-width:920px">¿Lo quieres en texto para copiar?</div>
<div class="abs mano" style="left:90px;top:495px;font-size:96px;line-height:1;color:{T};transform:rotate(-3deg)">Comenta PROMPT</div>
<div class="abs" style="left:10px;top:415px">{d.circ(T, 860, 250, 6)}</div>
<div class="abs" style="left:84px;top:680px;font-size:48px;line-height:1.4;max-width:880px">y te lo mando por privado. 📌 Y guárdalo para la vuelta de vacaciones.</div>
<div class="abs mano" style="left:90px;top:960px;font-size:56px;color:{S};line-height:1.1;transform:rotate(-1.5deg)">Más ideas en el blog · enlace en la bio</div>
{MARCA}''', "#F8E3D6"))

render(s, sys.argv[1])
