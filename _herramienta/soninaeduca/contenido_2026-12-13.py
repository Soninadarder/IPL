# 13-12-2026 · «¿El móvil duerme en su cuarto?» · pantallas en casa (para empezar la semana)
pantallas = []
NOC = "#24304A"; LUNA = "#F2D27A"

# Portada (1,8 s): noche, pregunta grande desde el fotograma 1, luego luna, subrayado y pósit
p_a = (f'<div class="abs" style="left:80px;top:330px;font-size:112px;font-weight:700;line-height:1.02;color:#F4EBDD">¿El móvil<br>duerme en</div>'
       f'<div class="abs" style="left:60px;top:580px;font-size:170px;font-weight:700;line-height:.92;color:{LUNA};transform:rotate(-2.5deg)">su cuarto?</div>'
       f'<div class="abs" style="right:100px;top:330px;font-size:120px;transform:rotate(-8deg)">📱</div>{MAR.replace("font-size:34px", "font-size:34px;color:#F4EBDD")}', NOC)
p_b = (p_a[0].split('<div class="marca"')[0] +
       f'<div class="abs" style="left:80px;top:770px">{d.sub("#F4EBDD", 700, 12)}</div>'
       f'<div class="abs" style="right:110px;top:900px;font-size:110px;transform:rotate(10deg)">🌙</div>'
       f'<div class="posit" style="left:100px;top:1150px;width:840px;background:#FFE680;transform:rotate(2deg)"><div class="cinta" style="top:-26px;left:280px;transform:rotate(-5deg)"></div>'
       f'<span class="mano" style="font-size:86px;line-height:1.05">3 cambios para esta semana 👇</span></div>'
       f'{MAR.replace("font-size:34px", "font-size:34px;color:#F4EBDD")}', NOC)
pantallas.append([(p_a, 0.6), (p_b, 1.2)])

# Idea 1: número gigante a la derecha, título a la izquierda, cargador común
i1a = (f'<div class="abs num" style="right:40px;top:140px;font-size:520px;color:{M};opacity:.85">1</div>'
       f'<div class="abs" style="left:90px;top:560px;font-size:128px;font-weight:700;line-height:.98;max-width:760px">Los móviles<br><span style="color:{T}">duermen fuera</span></div>{MAR}', "#F7EEDF")
i1b = (i1a[0].replace(MAR, '') +
       f'<div class="abs" style="left:100px;top:1020px;font-size:78px;font-weight:700;line-height:1.18;max-width:860px">Un <span class="fosfo">cargador común en el salón</span>, para todos.</div>'
       f'<div class="abs mano" style="left:420px;top:1440px;font-size:88px;color:{R};transform:rotate(-3deg)">el mío también 🔌</div>'
       f'<div class="abs" style="left:170px;top:1350px">{d.flecha(R, 190, 20)}</div>{MAR}', "#F7EEDF")
pantallas.append([(i1a, 1.2), (i1b, 4.6)])

# Idea 2: banda de color horizontal girada, pósit con la cesta
i2a = (f'<div class="abs" style="left:-60px;top:330px;width:1200px;height:440px;background:{S};transform:rotate(2.5deg)"></div>'
       f'<div class="abs num" style="left:90px;top:380px;font-size:170px;color:#F7EEDF">2</div>'
       f'<div class="abs" style="left:300px;top:450px;font-size:120px;font-weight:700;line-height:1;color:#F7EEDF">Mesa sin<br>pantallas</div>{MAR}', "#EEF0E4")
i2b = (i2a[0].replace(MAR, '') +
       f'<div class="posit" style="left:120px;top:980px;width:840px;background:#FFFFFF;transform:rotate(-2deg)"><div class="cinta" style="top:-24px;right:90px;transform:rotate(6deg)"></div>'
       f'<span style="font-size:78px;font-weight:700;line-height:1.15">En las comidas se habla: una cesta para los móviles 🧺</span></div>{MAR}', "#EEF0E4")
pantallas.append([(i2a, 1.2), (i2b, 4.6)])

# Idea 3 (la sorpresa): centrado, «Empieza tú» enorme en círculo
i3a = (f'<div class="abs num" style="left:0;width:1080px;top:200px;text-align:center;font-size:130px;color:{R}">3</div>'
       f'<div class="abs" style="left:0;width:1080px;top:420px;text-align:center;font-size:210px;font-weight:700;line-height:.95;transform:rotate(-2deg)">Empieza<br>tú</div>'
       f'<div class="abs" style="left:330px;top:600px">{d.circ(T, 420, 230, 9)}</div>{MAR}', "#FAE6DA")
i3b = (i3a[0].replace(MAR, '') +
       f'<div class="abs" style="left:110px;top:1000px;width:860px;text-align:center;font-size:76px;font-weight:500;line-height:1.2">Ellos no hacen lo que decimos: <b class="fosfo rosa">hacen lo que ven</b>.</div>'
       f'<div class="abs mano" style="left:0;width:1080px;text-align:center;top:1400px;font-size:90px;color:{T};transform:rotate(2deg)">deja el tuyo 😉</div>{MAR}', "#FAE6DA")
pantallas.append([(i3a, 1.2), (i3b, 4.6)])

# Frase final emotiva: noche
f_a = (f'<div class="abs" style="left:90px;top:520px;font-size:130px;font-weight:700;line-height:1;color:#F4EBDD">Menos<br>pantalla…</div>', NOC)
f_b = (f_a[0] + f'<div class="posit" style="right:90px;top:900px;width:780px;background:{LUNA};transform:rotate(-2deg)"><span style="font-size:100px;font-weight:700;line-height:1.05">…más <span class="fosfo rosa">mirada</span>.</span></div>'
       f'<div class="abs mano" style="left:150px;top:1320px;font-size:84px;color:{LUNA};transform:rotate(2deg)">buena semana 🧡</div>', NOC)
pantallas.append([(f_a, 0.8), (f_b, 4.2)])

# Cierre con firma
c = (f'<div class="abs" style="left:90px;top:540px;font-size:70px;white-space:nowrap;font-weight:700;line-height:1.1;transform:rotate(-1deg)">Sígueme para más ideas<br>para <span class="fosfo">educar en familia</span></div>'
     f'<div class="abs" style="right:120px;top:830px">{d.estrella(M, 90)}</div>'
     f'<div class="abs mano" style="left:180px;top:1010px;font-size:120px;color:{R};transform:rotate(-4deg)">— Sonina</div>'
     f'<div class="abs" style="left:0;width:1080px;top:1300px;text-align:center;font-size:54px;font-weight:700">@soninaeduca</div>', "#F7EEDF")
pantallas.append([(c, 3.5)])
