#!/usr/bin/env python3
"""Generador de reels de @soninaeduca (versión 06-12-2026, estilo humano).

Uso: python3 reel_soninaeduca.py SALIDA/ [MUSICA.mp3 VOLUMEN]
  Sin música solo genera las diapositivas, la portada y el montaje en miniatura.
Necesita carrusel.py (render + doodle, fuentes de @soninaeduca: Fraunces + Caveat, en base64) en la misma carpeta.
Cada pantalla = lista de estados (html, segundos). El último estado (pantalla completa) dura ≥ 4 s.
Para un reel nuevo cambia solo el bloque CONTENIDO.
"""
import sys, subprocess, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import carrusel; carrusel.ESTILO = "soninaeduca"  # letra propia de @soninaeduca
from carrusel import render, doodle as d

N = "#2B2A3F"; T = "#D9734E"; M = "#E8B04B"; S = "#7FA37A"; R = "#C9576B"
OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
MAR = '<div class="marca" style="right:70px;bottom:110px;font-size:34px">@soninaeduca</div>'

# ───────── CONTENIDO (6-12-2026 · «¿Su cuarto parece un campo de batalla?» · orden) ─────────
pantallas = []

# Portada: pregunta grande con «campo de batalla» enorme y girado + pósit
p_a = (f'<div class="abs" style="left:80px;top:300px;font-size:110px;font-weight:700;line-height:1">¿Su cuarto<br>parece un</div>'
       f'<div class="abs" style="left:60px;top:560px;font-size:150px;font-weight:700;line-height:.95;color:{T};transform:rotate(-2.5deg)">campo de<br>batalla?</div>'
       f'<div class="abs" style="left:90px;top:900px">{d.sub(N, 560, 11)}</div>'
       f'<div class="abs" style="right:90px;top:330px;font-size:110px;transform:rotate(12deg)">🧦</div>{MAR}', "#F4EBDD")
p_b = (p_a[0].replace(MAR, '') +
       f'<div class="abs" style="right:130px;top:1010px;font-size:96px;transform:rotate(-8deg)">🧸</div>'
       f'<div class="posit" style="left:100px;top:1160px;width:860px;background:#CFE8D5;transform:rotate(2deg)"><div class="cinta" style="top:-26px;left:300px;transform:rotate(-4deg)"></div>'
       f'<span class="mano" style="font-size:84px;line-height:1.05">3 ideas para empezar la semana con orden 👇</span></div>{MAR}', "#F4EBDD")
pantallas.append([(p_a, 1.0), (p_b, 4.0)])

# Idea 1: bloque de color diagonal, texto claro, nota manuscrita
i1a = (f'<div class="abs" style="left:-60px;top:230px;width:1200px;height:560px;background:{T};transform:rotate(2deg)"></div>'
       f'<div class="abs num" style="right:90px;top:270px;font-size:170px;color:#F4EBDD">1</div>'
       f'<div class="abs" style="left:90px;top:420px;font-size:112px;font-weight:700;line-height:1;color:#F4EBDD;max-width:760px">Un sitio para cada cosa</div>{MAR}', "#FBF1E6")
i1b = (i1a[0].replace(MAR, '') +
       f'<div class="abs" style="left:100px;top:930px;font-size:74px;font-weight:700;line-height:1.12;max-width:880px">Y que lo <span class="fosfo">elija él</span>.<br>Si no tiene sitio, acaba en el suelo.</div>'
       f'<div class="abs" style="left:560px;top:1250px">{d.flecha(R, 170, 160)}</div>'
       f'<div class="abs mano" style="left:110px;top:1430px;font-size:68px;color:{R};transform:rotate(-2deg)">a los peques: cajas con dibujo 🖍️</div>{MAR}', "#FBF1E6")
pantallas.append([(i1a, 1.2), (i1b, 4.6)])

# Idea 2: número enorme a la izquierda, «5 minutos» gigante, pósit amarillo a la derecha
i2a = (f'<div class="abs num" style="left:40px;top:150px;font-size:560px;color:{S};opacity:.85">2</div>'
       f'<div class="abs" style="right:80px;top:640px;text-align:right;font-size:150px;font-weight:700;line-height:.95">5 minutos<br><span style="font-size:90px">de orden</span></div>{MAR}', "#EEF2E6")
i2b = (i2a[0].replace(MAR, '') +
       f'<div class="posit" style="right:90px;top:1030px;width:800px;background:#FFF3B0;transform:rotate(-1.8deg)"><div class="cinta" style="top:-24px;right:80px;transform:rotate(7deg)"></div>'
       f'<span style="font-size:66px;font-weight:700;line-height:1.15">Antes de cenar, todos a la vez, con música y cronómetro ⏱️</span></div>'
       f'<div class="abs mano" style="left:120px;top:1560px;font-size:74px;color:{T};transform:rotate(3deg)">yo también recojo 😉</div>{MAR}', "#EEF2E6")
pantallas.append([(i2a, 1.2), (i2b, 4.6)])

# Idea 3: centrado, palabra en círculo, emotiva (Navidad)
i3a = (f'<div class="abs num" style="left:0;width:1080px;top:200px;text-align:center;font-size:140px;color:{R}">3</div>'
       f'<div class="abs" style="left:0;width:1080px;top:420px;text-align:center;font-size:112px;font-weight:700;line-height:1;transform:rotate(-1.5deg)">Antes de Navidad,<br>haced hueco</div>'
       f'<div class="abs" style="left:300px;top:660px">{d.sub(R, 480, 11)}</div>{MAR}', "#F8E3D6")
i3b = (i3a[0].replace(MAR, '') +
       f'<div class="abs" style="left:120px;top:850px;font-size:66px;font-weight:500;line-height:1.22;max-width:840px">Que elija juguetes en buen estado para <b class="fosfo rosa">regalar a otros niños</b>.</div>'
       f'<div class="posit" style="left:170px;top:1250px;width:740px;background:#FFFFFF;transform:rotate(2.5deg)"><div class="cinta" style="top:-24px;left:60px;transform:rotate(-7deg)"></div>'
       f'<span class="mano" style="font-size:72px;line-height:1.05">orden + generosidad, en una tarde 🎁</span></div>{MAR}', "#F8E3D6")
pantallas.append([(i3a, 1.2), (i3b, 4.6)])

# Frase final: fondo oscuro
f_a = (f'<div class="abs" style="left:90px;top:520px;font-size:120px;font-weight:700;line-height:1;color:#F4EBDD;max-width:900px">El orden de fuera…</div>', N)
f_b = (f_a[0] + f'<div class="posit" style="right:90px;top:860px;width:820px;transform:rotate(-2deg)"><span style="font-size:80px;font-weight:700;line-height:1.1">…ayuda a poner <span class="fosfo">orden dentro</span>.</span></div>'
       f'<div class="abs mano" style="left:130px;top:1300px;font-size:70px;color:{M};transform:rotate(2deg)">empezad este lunes 🙌</div>', N)
pantallas.append([(f_a, 0.8), (f_b, 4.2)])

# Cierre con firma
c = (f'<div class="abs" style="left:90px;top:540px;font-size:70px;white-space:nowrap;font-weight:700;line-height:1.1;transform:rotate(-1deg)">Sígueme para más ideas<br>para <span class="fosfo">educar en familia</span></div>'
     f'<div class="abs" style="right:120px;top:830px">{d.estrella(T, 90)}</div>'
     f'<div class="abs mano" style="left:180px;top:1010px;font-size:120px;color:{R};transform:rotate(-4deg)">— Sonina</div>'
     f'<div class="abs" style="left:0;width:1080px;top:1300px;text-align:center;font-size:54px;font-weight:700">@soninaeduca</div>', "#FBF1E6")
pantallas.append([(c, 4.0)])
# ───────── FIN CONTENIDO ─────────

estados = [e for p in pantallas for e, _ in p]
nombres = [f"p{i}_{j}" for i, p in enumerate(pantallas) for j in range(len(p))]
render(estados, OUT, 1080, 1920, "png", nombres)
render([pantallas[0][-1][0]], OUT, 1080, 1920, "jpg", ["portada"])
# montaje en miniatura de las pantallas completas
fin = [str(OUT / f"p{i}_{len(p)-1}.png") for i, p in enumerate(pantallas)]
subprocess.run(["ffmpeg", "-v", "error", "-y", *sum([["-i", f] for f in fin], []), "-filter_complex",
                "".join(f"[{k}:v]scale=270:480[s{k}];" for k in range(len(fin))) + "".join(f"[s{k}]" for k in range(len(fin))) +
                f"hstack=inputs={len(fin)}", str(OUT / "montaje.png")], check=True)
if len(sys.argv) < 3:
    sys.exit(0)

FPS = 30; TRS = [0.5, 0.4, 0.6, 0.4, 0.5, 0.5]
trans = ["fade", "slideleft", "zoomin", "slideup", "fade", "smoothright"]
clips, durs = [], []
for i, p in enumerate(pantallas):
    tr = TRS[i % len(TRS)] if i < len(pantallas) - 1 else 0
    lista = OUT / f"l{i}.txt"; lineas = []
    for j, (_, t) in enumerate(p):
        lineas += [f"file 'p{i}_{j}.png'", f"duration {t + (tr if j == len(p) - 1 else 0):.2f}"]
    lineas.append(f"file 'p{i}_{len(p)-1}.png'"); lista.write_text("\n".join(lineas))
    dur = sum(t for _, t in p) + tr; nfr = int(dur * FPS)
    z = f"1+0.04*on/{nfr}" if i % 2 == 0 else f"1.04-0.04*on/{nfr}"
    cl = OUT / f"c{i}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lista),
                    "-vf", f"fps={FPS},scale=2160:3840,zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps={FPS},format=yuv420p",
                    "-frames:v", str(nfr), "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", str(cl)], check=True)
    clips.append(cl); durs.append((dur, tr))
inputs = sum([["-i", str(x)] for x in clips], [])
fc, prev, off = [], "[0:v]", 0
for i in range(1, len(clips)):
    off += durs[i - 1][0] - durs[i - 1][1]
    fc.append(f"{prev}[{i}:v]xfade=transition={trans[(i-1)%len(trans)]}:duration={durs[i-1][1]}:offset={off:.2f}[v{i}]"); prev = f"[v{i}]"
total = sum(a for a, _ in durs) - sum(b for _, b in durs)
inputs += ["-i", sys.argv[2]]
fc.append(f"[{len(clips)}:a]atrim=0:{total:.2f},asetpts=PTS-STARTPTS,volume={sys.argv[3] if len(sys.argv) > 3 else 0.5},afade=t=in:d=1.5,afade=t=out:st={total-2.5:.2f}:d=2.5[a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc), "-map", prev, "-map", "[a]",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-r", str(FPS), "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "-t", f"{total:.2f}", str(OUT / "reel.mp4")], check=True)
print("duración", round(total, 2))
