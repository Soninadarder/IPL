# 11-12-2026 · «¿Sabes qué le pregunta tu hijo a la IA?» · IA explicada a padres (plan para el finde)
pantallas = []
V = "#3E7F86"  # verde azulado de esta semana

# Portada (1,8 s): pregunta visible desde el fotograma 1; luego entran subrayado, emoji y pósit
p_a = (f'<div class="abs" style="left:80px;top:330px;font-size:104px;font-weight:700;line-height:1.02">¿Sabes qué<br>le pregunta<br>tu hijo</div>'
       f'<div class="abs" style="left:70px;top:690px;font-size:190px;font-weight:700;line-height:.9;color:{V};transform:rotate(-3deg)">a la IA?</div>'
       f'<div class="abs" style="right:90px;top:360px;font-size:120px;transform:rotate(10deg)">🤖</div>{MAR}', "#F3ECE2")
p_b = (p_a[0].replace(MAR, '') +
       f'<div class="abs" style="left:90px;top:900px">{d.sub(T, 640, 13)}</div>'
       f'<div class="posit" style="left:120px;top:1150px;width:820px;background:#FFE3D3;transform:rotate(-2deg)"><div class="cinta" style="top:-26px;left:320px;transform:rotate(5deg)"></div>'
       f'<span class="mano" style="font-size:88px;line-height:1.05">3 ideas para este finde 👇</span></div>{MAR}', "#F3ECE2")
pantallas.append([(p_a, 0.6), (p_b, 1.2)])

# Idea 1: título enorme arriba a la derecha, número en círculo, texto en pósit amarillo
i1a = (f'<div class="abs" style="left:90px;top:230px">{d.circ(T, 230, 200, 8)}</div>'
       f'<div class="abs num" style="left:160px;top:265px;font-size:140px;color:{T}">1</div>'
       f'<div class="abs" style="right:80px;top:470px;text-align:right;font-size:140px;font-weight:700;line-height:.95">Probadla<br><span style="color:{V}">juntos</span></div>{MAR}', "#FBF4EA")
i1b = (i1a[0].replace(MAR, '') +
       f'<div class="posit" style="left:100px;top:900px;width:860px;background:#FFF1A8;transform:rotate(1.5deg)"><div class="cinta" style="top:-24px;left:80px;transform:rotate(-6deg)"></div>'
       f'<span style="font-size:76px;font-weight:700;line-height:1.15">Pedidle una receta, un plan o un chiste 🍪</span></div>'
       f'<div class="abs mano" style="left:150px;top:1440px;font-size:84px;color:{R};transform:rotate(-3deg)">mejor a tu lado 😉</div>{MAR}', "#FBF4EA")
pantallas.append([(i1a, 1.2), (i1b, 4.6)])

# Idea 2: bloque oscuro arriba con texto claro, frase con fosforito abajo
i2a = (f'<div class="abs" style="left:-40px;top:180px;width:1160px;height:620px;background:{N};transform:rotate(-2deg)"></div>'
       f'<div class="abs num" style="left:90px;top:250px;font-size:200px;color:{M}">2</div>'
       f'<div class="abs" style="left:90px;top:480px;font-size:120px;font-weight:700;line-height:1;color:#F3ECE2">Buscad sus<br>errores 🧐</div>{MAR}', "#EAF1EF")
i2b = (i2a[0].replace(MAR, '') +
       f'<div class="abs" style="left:100px;top:950px;font-size:78px;font-weight:700;line-height:1.18;max-width:880px">Preguntadle por vuestro pueblo: verá que a veces <span class="fosfo">se inventa cosas</span>.</div>'
       f'<div class="abs" style="right:140px;top:1420px">{d.flecha(V, 170, 180)}</div>{MAR}', "#EAF1EF")
pantallas.append([(i2a, 1.2), (i2b, 4.6)])

# Idea 3: centrado, palabra suelta gigante, regla de casa en manuscrita
i3a = (f'<div class="abs num" style="left:0;width:1080px;top:200px;text-align:center;font-size:130px;color:{V}">3</div>'
       f'<div class="abs" style="left:0;width:1080px;top:400px;text-align:center;font-size:120px;font-weight:700;line-height:1">Primero<br><span style="font-size:200px;color:{T}">piensas tú</span></div>{MAR}', "#F8E9DE")
i3b = (i3a[0].replace(MAR, '') +
       f'<div class="abs" style="left:110px;top:900px;width:860px;text-align:center;font-size:72px;font-weight:500;line-height:1.2">Antes de preguntar a la IA, <b>dime qué crees tú</b>.</div>'
       f'<div class="posit" style="left:250px;top:1230px;width:580px;background:#FFFFFF;transform:rotate(-2.5deg)"><div class="cinta" style="top:-24px;right:60px;transform:rotate(8deg)"></div>'
       f'<span class="mano" style="font-size:86px;line-height:1">regla de casa 💡</span></div>{MAR}', "#F8E9DE")
pantallas.append([(i3a, 1.2), (i3b, 4.6)])

# Frase final emotiva: fondo verde azulado
f_a = (f'<div class="abs" style="left:90px;top:520px;font-size:130px;font-weight:700;line-height:1;color:#F3ECE2;transform:rotate(-1.5deg)">La IA<br>no educa…</div>', V)
f_b = (f_a[0] + f'<div class="posit" style="right:90px;top:900px;width:800px;transform:rotate(2deg)"><span style="font-size:96px;font-weight:700;line-height:1.05">…le <span class="fosfo">acompañas tú</span>.</span></div>'
       f'<div class="abs mano" style="left:140px;top:1320px;font-size:78px;color:#FFE3A0;transform:rotate(-2deg)">eso no lo hace ninguna máquina 🧡</div>', V)
pantallas.append([(f_a, 0.8), (f_b, 4.2)])

# Cierre con firma
c = (f'<div class="abs" style="left:90px;top:540px;font-size:70px;white-space:nowrap;font-weight:700;line-height:1.1;transform:rotate(-1deg)">Sígueme para más ideas<br>para <span class="fosfo">educar en familia</span></div>'
     f'<div class="abs" style="right:120px;top:830px">{d.garabato(V, 170)}</div>'
     f'<div class="abs mano" style="left:180px;top:1010px;font-size:120px;color:{T};transform:rotate(-4deg)">— Sonina</div>'
     f'<div class="abs" style="left:0;width:1080px;top:1300px;text-align:center;font-size:54px;font-weight:700">@soninaeduca</div>', "#FBF4EA")
pantallas.append([(c, 3.5)])
