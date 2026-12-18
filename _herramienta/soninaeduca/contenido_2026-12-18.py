# 18-12-2026 · «¿Comida de Navidad y tus hijos sin saludar?» · cortesía en familia (práctico para el finde)
pantallas = []
VER = "#2F5D4E"; ORO = "#E8B04B"; CREMA = "#F6EEDC"

# Portada (1,8 s): verde abeto, pregunta grande desde el fotograma 1; luego subrayado, emoji y pósit
p_a = (f'<div class="abs" style="left:80px;top:300px;font-size:108px;font-weight:700;line-height:1.02;color:{CREMA}">¿Comida de<br>Navidad y tus<br>hijos…</div>'
       f'<div class="abs" style="left:60px;top:670px;font-size:150px;font-weight:700;line-height:.92;white-space:nowrap;color:{ORO};transform:rotate(-2.5deg)">sin saludar?</div>'
       f'<div class="abs" style="right:90px;top:330px;font-size:120px;transform:rotate(9deg)">🎄</div>{MAR.replace("font-size:34px", "font-size:34px;color:" + CREMA)}', VER)
p_b = (p_a[0].split('<div class="marca"')[0] +
       f'<div class="abs" style="left:80px;top:870px">{d.sub(CREMA, 820, 12)}</div>'
       f'<div class="posit" style="left:110px;top:1130px;width:840px;background:#FFE3D3;transform:rotate(-2deg)"><div class="cinta" style="top:-26px;left:320px;transform:rotate(4deg)"></div>'
       f'<span class="mano" style="font-size:86px;line-height:1.05">3 trucos para este finde 👇</span></div>'
       f'{MAR.replace("font-size:34px", "font-size:34px;color:" + CREMA)}', VER)
pantallas.append([(p_a, 0.6), (p_b, 1.2)])

# Idea 1: número gigante a la izquierda girado, título a la derecha, texto en pósit blanco
i1a = (f'<div class="abs num" style="left:50px;top:180px;font-size:480px;color:{R};opacity:.9;transform:rotate(-4deg)">1</div>'
       f'<div class="abs" style="right:80px;top:300px;text-align:right;font-size:132px;font-weight:700;line-height:.98">Ensayad<br><span style="color:{T}">el saludo</span></div>{MAR}', "#FBF3E6")
i1b = (i1a[0].replace(MAR, '') +
       f'<div class="posit" style="left:110px;top:860px;width:860px;background:#FFFFFF;transform:rotate(1.5deg)"><div class="cinta" style="top:-24px;right:100px;transform:rotate(-5deg)"></div>'
       f'<span style="font-size:76px;font-weight:700;line-height:1.18">Antes de salir, en casa: <span class="fosfo">mirar a los ojos</span>, sonreír y dar un beso.</span></div>'
       f'<div class="abs mano" style="left:200px;top:1480px;font-size:90px;color:{R};transform:rotate(-3deg)">jugando sale solo 😊</div>{MAR}', "#FBF3E6")
pantallas.append([(i1a, 1.2), (i1b, 4.6)])

# Idea 2: bloque de color vertical a la izquierda, palabra suelta enorme
i2a = (f'<div class="abs" style="left:0;top:0;width:330px;height:1920px;background:{M}"></div>'
       f'<div class="abs num" style="left:90px;top:250px;font-size:220px;color:#FFFFFF">2</div>'
       f'<div class="abs" style="left:390px;top:330px;font-size:118px;font-weight:700;line-height:1">Un<br>encargo<br><span style="color:{VER}">en la mesa</span></div>{MAR}', "#F3EFE4")
i2b = (i2a[0].replace(MAR, '') +
       f'<div class="abs" style="left:390px;top:860px;width:600px;font-size:72px;font-weight:500;line-height:1.22">Poner la mesa o pasar el pan: quien ayuda se siente <b class="fosfo">parte de la familia</b>.</div>'
       f'<div class="abs" style="left:150px;top:1460px">{d.flecha(N, 200, -15)}</div>'
       f'<div class="abs mano" style="left:400px;top:1480px;font-size:88px;color:{T};transform:rotate(-2deg)">y se portan mejor ✨</div>{MAR}', "#F3EFE4")
pantallas.append([(i2a, 1.2), (i2b, 4.6)])

# Idea 3 (la emotiva): centrado, «gracias» manuscrito enorme dentro de un círculo
i3a = (f'<div class="abs num" style="left:0;width:1080px;top:200px;text-align:center;font-size:120px;color:{S}">3</div>'
       f'<div class="abs" style="left:0;width:1080px;top:330px;text-align:center;font-size:96px;font-weight:700">Un</div>'
       f'<div class="abs mano" style="left:0;width:1080px;top:500px;text-align:center;font-size:200px;color:{R};transform:rotate(-3deg)">¡gracias!</div>'
       f'<div class="abs" style="left:190px;top:470px">{d.circ(ORO, 700, 290, 9)}</div>'
       f'<div class="abs" style="left:0;width:1080px;top:820px;text-align:center;font-size:96px;font-weight:700">a quien cocinó</div>{MAR}', "#FAE9DF")
i3b = (i3a[0].replace(MAR, '') +
       f'<div class="abs" style="left:120px;top:1060px;width:840px;text-align:center;font-size:74px;font-weight:500;line-height:1.22">Que se levanten a decírselo. <b class="fosfo rosa">La abuela no lo olvidará.</b></div>'
       f'<div class="abs mano" style="left:0;width:1080px;text-align:center;top:1440px;font-size:88px;color:{VER};transform:rotate(2deg)">y tú tampoco 🥹</div>{MAR}', "#FAE9DF")
pantallas.append([(i3a, 1.2), (i3b, 4.6)])

# Frase final emotiva: verde abeto con estrella
f_a = (f'<div class="abs" style="left:90px;top:480px;font-size:120px;font-weight:700;line-height:1.02;color:{CREMA}">Las buenas<br>maneras…</div>'
       f'<div class="abs" style="right:120px;top:430px">{d.estrella(ORO, 110)}</div>', VER)
f_b = (f_a[0] + f'<div class="posit" style="left:120px;top:860px;width:840px;background:{ORO};transform:rotate(-2deg)"><span style="font-size:96px;font-weight:700;line-height:1.05">…son cariño <span class="fosfo rosa">que se ve</span>.</span></div>'
       f'<div class="abs mano" style="left:180px;top:1300px;font-size:88px;color:{CREMA};transform:rotate(2deg)">feliz finde en familia 🎄</div>', VER)
pantallas.append([(f_a, 0.8), (f_b, 4.2)])

# Cierre con firma
c = (f'<div class="abs" style="left:90px;top:540px;font-size:70px;white-space:nowrap;font-weight:700;line-height:1.1;transform:rotate(-1deg)">Sígueme para más ideas<br>para <span class="fosfo">educar en familia</span></div>'
     f'<div class="abs" style="right:120px;top:830px">{d.estrella(M, 90)}</div>'
     f'<div class="abs mano" style="left:180px;top:1010px;font-size:120px;color:{R};transform:rotate(-4deg)">— Sonina</div>'
     f'<div class="abs" style="left:0;width:1080px;top:1300px;text-align:center;font-size:54px;font-weight:700">@soninaeduca</div>', "#FBF3E6")
pantallas.append([(c, 3.5)])
