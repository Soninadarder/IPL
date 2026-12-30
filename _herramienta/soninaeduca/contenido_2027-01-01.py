# --- piezas de composición (enero 2027) ---
def marca(col=None):
    return MAR if not col else MAR.replace("font-size:34px", "font-size:34px;color:" + col)

def portada(l1, grande, l3, emoji, posit, bg, c1, cg, cp, size=150):
    a = (f'<div class="abs" style="left:80px;top:300px;font-size:108px;font-weight:700;line-height:1.02;color:{c1}">{l1}</div>'
         f'<div class="abs" style="left:60px;top:{300+ (l1.count("<br>")+1)*112 + 20}px;font-size:{size}px;font-weight:700;line-height:.92;white-space:nowrap;color:{cg};transform:rotate(-2.5deg)">{grande}</div>'
         + (f'<div class="abs" style="left:85px;top:{300+(l1.count("<br>")+1)*112+40+size}px;font-size:100px;font-weight:700;color:{c1}">{l3}</div>' if l3 else '') +
         f'<div class="abs" style="right:90px;top:150px;font-size:110px;transform:rotate(9deg)">{emoji}</div>')
    yb = 300+(l1.count("<br>")+1)*112+40+size+(120 if l3 else 0)
    b = (a + f'<div class="abs" style="left:80px;top:{yb}px">{d.sub(cg, 760, 12)}</div>'
         f'<div class="posit" style="left:110px;top:{yb+230}px;width:840px;background:{cp};transform:rotate(-2deg)"><div class="cinta" style="top:-26px;left:320px;transform:rotate(4deg)"></div>'
         f'<span class="mano" style="font-size:86px;line-height:1.05">{posit}</span></div>')
    return [((a + marca(c1 if c1 != N else None), bg), 0.6), ((b + marca(c1 if c1 != N else None), bg), 1.2)]

def idea_num_izq(n, t1, t2, texto, nota, bg, cn, ct, cnota):
    a = (f'<div class="abs num" style="left:50px;top:180px;font-size:480px;color:{cn};opacity:.9;transform:rotate(-4deg)">{n}</div>'
         f'<div class="abs" style="right:80px;top:300px;text-align:right;font-size:124px;font-weight:700;line-height:.98">{t1}<br><span style="color:{ct}">{t2}</span></div>')
    b = (a + f'<div class="posit" style="left:110px;top:860px;width:860px;background:#FFFFFF;transform:rotate(1.5deg)"><div class="cinta" style="top:-24px;right:100px;transform:rotate(-5deg)"></div>'
         f'<span style="font-size:74px;font-weight:700;line-height:1.18">{texto}</span></div>'
         f'<div class="abs mano" style="left:160px;top:1480px;font-size:86px;white-space:nowrap;color:{cnota};transform:rotate(-3deg)">{nota}</div>')
    return [((a + MAR, bg), 1.2), ((b + MAR, bg), 4.6)]

def idea_bloque(n, t1, t2, texto, nota, bg, cb, ct, cnota):
    a = (f'<div class="abs" style="left:0;top:0;width:330px;height:1920px;background:{cb}"></div>'
         f'<div class="abs num" style="left:90px;top:250px;font-size:220px;color:#FFFFFF">{n}</div>'
         f'<div class="abs" style="left:390px;top:330px;font-size:112px;font-weight:700;line-height:1">{t1}<br><span style="color:{ct}">{t2}</span></div>')
    b = (a + f'<div class="abs" style="left:390px;top:880px;width:610px;font-size:70px;font-weight:500;line-height:1.22">{texto}</div>'
         f'<div class="abs" style="left:150px;top:1460px">{d.flecha(N, 200, -15)}</div>'
         f'<div class="abs mano" style="left:400px;top:1480px;font-size:84px;white-space:nowrap;color:{cnota};transform:rotate(-2deg)">{nota}</div>')
    return [((a + MAR, bg), 1.2), ((b + MAR, bg), 4.6)]

def idea_banda(n, t1, t2, texto, nota, bg, cband, cn, cnota):
    a = (f'<div class="abs" style="left:-40px;top:250px;width:1160px;height:420px;background:{cband};transform:rotate(-2deg)"></div>'
         f'<div class="abs num" style="left:100px;top:320px;font-size:190px;color:{cn}">{n}</div>'
         f'<div class="abs" style="left:300px;top:330px;font-size:108px;font-weight:700;line-height:1.02;color:#FBF5EC">{t1}<br>{t2}</div>')
    b = (a + f'<div class="abs" style="left:100px;top:880px;width:880px;font-size:78px;font-weight:700;line-height:1.2">{texto}</div>'
         f'<div class="abs mano" style="left:140px;top:1440px;font-size:84px;white-space:nowrap;color:{cnota};transform:rotate(-3deg)">{nota}</div>')
    return [((a + MAR, bg), 1.2), ((b + MAR, bg), 4.6)]

def idea_num_der(n, t1, t2, texto, nota, bg, cn, ct, cpos, cnota):
    a = (f'<div class="abs num" style="right:40px;top:150px;font-size:500px;color:{cn};opacity:.85;transform:rotate(3deg)">{n}</div>'
         f'<div class="abs" style="left:90px;top:420px;font-size:124px;font-weight:700;line-height:.98;max-width:700px">{t1}<br><span style="color:{ct}">{t2}</span></div>')
    b = (a + f'<div class="posit" style="left:110px;top:900px;width:850px;background:{cpos};transform:rotate(-1.5deg)"><div class="cinta" style="top:-24px;left:90px;transform:rotate(-6deg)"></div>'
         f'<span style="font-size:72px;font-weight:700;line-height:1.18">{texto}</span></div>'
         f'<div class="abs mano" style="left:200px;top:1500px;font-size:86px;white-space:nowrap;color:{cnota};transform:rotate(2deg)">{nota}</div>')
    return [((a + MAR, bg), 1.2), ((b + MAR, bg), 4.6)]

def idea_centro(n, arriba, grande, texto, nota, bg, cn, cg, cc, cnota, fondo_oscuro=False):
    ct = "#FFFFFF" if fondo_oscuro else N
    a = (f'<div class="abs num" style="left:0;width:1080px;top:190px;text-align:center;font-size:120px;color:{cn}">{n}</div>'
         f'<div class="abs" style="left:0;width:1080px;top:350px;text-align:center;font-size:100px;font-weight:700;color:{ct}">{arriba}</div>'
         f'<div class="abs" style="left:0;width:1080px;top:{560-min(190, int(1700/len(grande)))//2}px;text-align:center;font-size:{min(190, int(1700/len(grande)))}px;font-weight:700;line-height:.95;white-space:nowrap;color:{cg};transform:rotate(-2deg)">{grande}</div>'
         f'<div class="abs" style="left:240px;top:700px">{d.sub(cc, 600, 12)}</div>')
    b = (a + f'<div class="posit" style="left:120px;top:960px;width:840px;background:#FFFFFF;transform:rotate(1.5deg)"><span style="font-size:70px;font-weight:500;line-height:1.2">{texto}</span></div>'
         f'<div class="abs mano" style="left:0;width:1080px;text-align:center;top:1500px;font-size:86px;white-space:nowrap;color:{cnota};transform:rotate(-2deg)">{nota}</div>')
    mm = marca('#F4EBDD') if fondo_oscuro else MAR
    return [((a + mm, bg), 1.2), ((b + mm, bg), 4.6)]

def final(l1, l2, nota, bg, cl, cpos, cnota):
    a = (f'<div class="abs" style="left:90px;top:500px;font-size:118px;font-weight:700;line-height:1.02;color:{cl}">{l1}</div>'
         f'<div class="abs" style="right:110px;top:420px">{d.estrella(cpos, 100)}</div>')
    b = (a + f'<div class="posit" style="left:110px;top:900px;width:860px;background:{cpos};transform:rotate(-2deg)"><span style="font-size:92px;font-weight:700;line-height:1.08">{l2}</span></div>'
         f'<div class="abs mano" style="left:160px;top:1360px;font-size:86px;white-space:nowrap;color:{cnota};transform:rotate(2deg)">{nota}</div>')
    return [((a, bg), 0.8), ((b, bg), 4.2)]

def cierre(bg):
    c = (f'<div class="abs" style="left:90px;top:540px;font-size:70px;white-space:nowrap;font-weight:700;line-height:1.1;transform:rotate(-1deg)">Sígueme para más ideas<br>para <span class="fosfo">educar en familia</span></div>'
         f'<div class="abs" style="right:120px;top:830px">{d.estrella(M, 90)}</div>'
         f'<div class="abs mano" style="left:180px;top:1010px;font-size:120px;color:{R};transform:rotate(-4deg)">— Sonina</div>'
         f'<div class="abs" style="left:0;width:1080px;top:1300px;text-align:center;font-size:54px;font-weight:700">@soninaeduca</div>')
    return [((c, bg), 3.5)]
# --- fin de piezas ---
# 01-01-2027 · «¿Diez propósitos… o uno en familia?» · valores: constancia (práctico para el finde de Año Nuevo)
AZN = "#23395B"; DOR = "#E8C170"; CRE = "#F7F0E3"
pantallas = [
 portada("¿Diez propósitos<br>para 2027…", "o uno juntos?", "", "🥂", "3 pasos para este finde 👇", AZN, CRE, DOR, "#FFE3D3", 140),
 idea_num_izq("1", "Solo", "uno", 'Elegidlo entre todos, en la sobremesa. <span class="fosfo">Uno pequeño y concreto.</span>', "cenar juntos los martes 🍲", "#FBF3E6", R, T, R),
 idea_bloque("2", "A la", "nevera", 'Escribidlo en grande y que lo firme <b class="fosfo">toda la familia</b>, también los pequeños.', "con dibujos ✍️", "#F1EEE6", S, AZN, T),
 idea_centro("3", "Cada domingo,", "¿cómo vamos?", 'Cinco minutos para revisarlo con humor. Si falla una semana, <b class="fosfo">se vuelve a empezar</b>.', "eso es fortaleza 💪", "#FAE9DF", S, R, DOR, AZN),
 final("Lo que se<br>hace juntos…", '…se <span class="fosfo rosa">cumple</span>.', "feliz 2027 en familia ✨", AZN, CRE, DOR, DOR),
 cierre("#FBF3E6"),
]
