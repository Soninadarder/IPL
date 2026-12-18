# 20-12-2026 · «¿Vacaciones = pijama hasta las 12?» · tutoría/hábitos (para empezar la semana de vacaciones)
pantallas = []
AZ = "#2E4A7A"; NAR = "#F2A65A"; CREMA = "#F7F0E3"

# Portada (1,8 s): fondo crema, «pijama» enorme girado desde el fotograma 1; luego garabato, emoji y pósit
p_a = (f'<div class="abs" style="left:90px;top:300px;font-size:116px;font-weight:700;line-height:1.02">¿Vacaciones =</div>'
       f'<div class="abs" style="left:60px;top:460px;font-size:200px;font-weight:700;line-height:.9;color:{AZ};transform:rotate(-3deg)">pijama</div>'
       f'<div class="abs" style="left:90px;top:690px;font-size:124px;font-weight:700;line-height:1;color:{T}">hasta las 12?</div>'
       f'<div class="abs" style="right:90px;top:470px;font-size:130px;transform:rotate(-10deg)">😴</div>{MAR}', CREMA)
p_b = (p_a[0].replace(MAR, '') +
       f'<div class="abs" style="left:90px;top:850px">{d.sub(M, 720, 13)}</div>'
       f'<div class="posit" style="right:100px;top:1120px;width:820px;background:#D8E8F5;transform:rotate(2deg)"><div class="cinta" style="top:-26px;left:300px;transform:rotate(-5deg)"></div>'
       f'<span class="mano" style="font-size:86px;line-height:1.05">3 claves para esta semana 👇</span></div>{MAR}', CREMA)
pantallas.append([(p_a, 0.6), (p_b, 1.2)])

# Idea 1: banda azul arriba con el título, número en círculo, texto abajo
i1a = (f'<div class="abs" style="left:-40px;top:250px;width:1160px;height:420px;background:{AZ};transform:rotate(-2deg)"></div>'
       f'<div class="abs num" style="left:100px;top:320px;font-size:190px;color:{NAR}">1</div>'
       f'<div class="abs" style="left:300px;top:330px;font-size:112px;font-weight:700;line-height:1.02;color:{CREMA}">Una hora de<br>levantarse</div>{MAR}', "#FBF5EC")
i1b = (i1a[0].replace(MAR, '') +
       f'<div class="abs" style="left:100px;top:880px;width:880px;font-size:80px;font-weight:700;line-height:1.2">Más tarde que en el cole, pero <span class="fosfo">siempre la misma</span>.</div>'
       f'<div class="abs" style="left:100px;top:1260px;font-size:70px;font-weight:500;line-height:1.2;max-width:860px">El día empieza vestido.</div>'
       f'<div class="abs mano" style="left:140px;top:1460px;font-size:84px;white-space:nowrap;color:{R};transform:rotate(-3deg)">adiós pijama a mediodía 😅</div>{MAR}', "#FBF5EC")
pantallas.append([(i1a, 1.2), (i1b, 4.6)])

# Idea 2: número gigante a la derecha, título a la izquierda, pósit amarillo
i2a = (f'<div class="abs num" style="right:40px;top:150px;font-size:500px;color:{S};opacity:.85;transform:rotate(3deg)">2</div>'
       f'<div class="abs" style="left:90px;top:420px;font-size:128px;font-weight:700;line-height:.98;max-width:700px">Un encargo<br><span style="color:{T}">cada día</span></div>{MAR}', "#EEF2E6")
i2b = (i2a[0].replace(MAR, '') +
       f'<div class="posit" style="left:110px;top:900px;width:850px;background:#FFE680;transform:rotate(-1.5deg)"><div class="cinta" style="top:-24px;left:90px;transform:rotate(-6deg)"></div>'
       f'<span style="font-size:74px;font-weight:700;line-height:1.18">Hacer la cama, poner la mesa, sacar al perro: <span class="fosfo rosa">en vacaciones también se colabora</span>.</span></div>'
       f'<div class="abs mano" style="left:250px;top:1500px;font-size:88px;color:{AZ};transform:rotate(2deg)">que lo elija él ✋</div>{MAR}', "#EEF2E6")
pantallas.append([(i2a, 1.2), (i2b, 4.6)])

# Idea 3 (la sorpresa): naranja, «sin plan» enorme y centrado
i3a = (f'<div class="abs num" style="left:0;width:1080px;top:190px;text-align:center;font-size:120px;color:#FFFFFF">3</div>'
       f'<div class="abs" style="left:0;width:1080px;top:350px;text-align:center;font-size:110px;font-weight:700;color:{N}">Tiempo juntos</div>'
       f'<div class="abs" style="left:0;width:1080px;top:500px;text-align:center;font-size:220px;font-weight:700;line-height:.95;color:#FFFFFF;transform:rotate(-2deg)">sin plan</div>'
       f'<div class="abs" style="left:250px;top:720px">{d.sub(N, 580, 12)}</div>{MAR}', NAR)
i3b = (i3a[0].replace(MAR, '') +
       f'<div class="posit" style="left:120px;top:960px;width:840px;background:#FFFFFF;transform:rotate(1.5deg)"><span style="font-size:72px;font-weight:500;line-height:1.2">Un paseo, un juego, hacer galletas. No hace falta gastar: <b class="fosfo">hace falta estar</b>.</span></div>'
       f'<div class="abs mano" style="left:0;width:1080px;text-align:center;top:1500px;font-size:90px;color:{N};transform:rotate(-2deg)">eso es lo que recordarán 🧡</div>{MAR}', NAR)
pantallas.append([(i3a, 1.2), (i3b, 4.6)])

# Frase final emotiva: azul noche
f_a = (f'<div class="abs" style="left:90px;top:500px;font-size:120px;font-weight:700;line-height:1.02;color:{CREMA}">No necesitan<br>días perfectos…</div>', AZ)
f_b = (f_a[0] + f'<div class="posit" style="right:90px;top:880px;width:800px;background:{NAR};transform:rotate(-2deg)"><span style="font-size:96px;font-weight:700;line-height:1.05;white-space:nowrap">…te necesitan<br><span class="fosfo">a ti</span>.</span></div>'
       f'<div class="abs mano" style="left:160px;top:1320px;font-size:88px;color:{NAR};transform:rotate(2deg)">felices vacaciones 🎄</div>', AZ)
pantallas.append([(f_a, 0.8), (f_b, 4.2)])

# Cierre con firma
c = (f'<div class="abs" style="left:90px;top:540px;font-size:70px;white-space:nowrap;font-weight:700;line-height:1.1;transform:rotate(-1deg)">Sígueme para más ideas<br>para <span class="fosfo">educar en familia</span></div>'
     f'<div class="abs" style="right:120px;top:830px">{d.estrella(M, 90)}</div>'
     f'<div class="abs mano" style="left:180px;top:1010px;font-size:120px;color:{R};transform:rotate(-4deg)">— Sonina</div>'
     f'<div class="abs" style="left:0;width:1080px;top:1300px;text-align:center;font-size:54px;font-weight:700">@soninaeduca</div>', CREMA)
pantallas.append([(c, 3.5)])
