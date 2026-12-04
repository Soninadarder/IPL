#!/usr/bin/env python3
"""Generador de reels de @soninaeduca (versión 04-12-2026, estilo humano).

Uso: python3 reel_soninaeduca.py SALIDA/ [MUSICA.mp3 VOLUMEN]
  Sin música solo genera las diapositivas, la portada y el montaje en miniatura.
Necesita carrusel.py (render + doodle, fuentes Space Grotesk y Caveat en base64) en la misma carpeta.
Cada pantalla = lista de estados (html, segundos). El último estado (pantalla completa) dura ≥ 4 s.
Para un reel nuevo cambia solo el bloque CONTENIDO.
"""
import sys, subprocess, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from carrusel import render, doodle as d

N = "#2B2A3F"; T = "#D9734E"; M = "#E8B04B"; S = "#7FA37A"; R = "#C9576B"
OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
MAR = '<div class="marca" style="right:70px;bottom:110px;font-size:34px">@soninaeduca</div>'

# ───────── CONTENIDO (4-12-2026 · «¿Qué tal el cole?» «Bien.») ─────────
pantallas = []

# Portada: diálogo en bocadillos + nota manuscrita
p_a = (f'<div class="abs" style="left:70px;top:330px;font-size:118px;font-weight:700;line-height:1;transform:rotate(-1.5deg)">—¿Qué tal<br>el cole?</div>'
       f'<div class="abs" style="right:90px;top:690px;font-size:230px;font-weight:700;line-height:1;color:{T};transform:rotate(2deg)">—Bien.</div>'
       f'<div class="abs" style="right:120px;top:930px">{d.sub(N, 420, 10)}</div>{MAR}', "#F6EFE3")
p_b = (p_a[0].replace(MAR, '') +
       f'<div class="abs" style="left:110px;top:1010px;font-size:96px">🙄</div>'
       f'<div class="posit" style="left:90px;top:1180px;width:880px;transform:rotate(-2deg)"><div class="cinta" style="top:-26px;left:340px;transform:rotate(3deg)"></div>'
       f'<span class="mano" style="font-size:86px;line-height:1.05">3 trucos para que te cuente más este finde 👇</span></div>{MAR}', "#F6EFE3")
pantallas.append([(p_a, 1.0), (p_b, 4.0)])

# Idea 1: número enorme a la derecha, texto a la izquierda, pregunta en pósit
i1a = (f'<div class="abs num" style="right:40px;top:120px;font-size:600px;color:{M};opacity:.9">1</div>'
       f'<div class="abs" style="left:80px;top:560px;font-size:120px;font-weight:700;line-height:.98;max-width:760px">Pregunta <span class="fosfo">concreto</span></div>{MAR}', "#F3E6D3")
i1b = (i1a[0].replace(MAR, '') +
       f'<div class="posit" style="left:120px;top:960px;width:840px;background:#FFF3B0;transform:rotate(1.8deg)"><div class="cinta" style="top:-24px;left:60px;transform:rotate(-8deg)"></div>'
       f'<span style="font-size:64px;font-weight:700;line-height:1.15">«¿Con quién te has reído hoy?» abre más que «¿qué tal?»</span></div>'
       f'<div class="abs mano" style="left:140px;top:1460px;font-size:68px;color:{T};transform:rotate(-2deg)">palabra de madre de seis</div>{MAR}', "#F3E6D3")
pantallas.append([(i1a, 1.2), (i1b, 4.8)])

# Idea 2: bloque de color arriba, texto centrado, nota abajo a la derecha
i2a = (f'<div class="abs" style="left:-40px;top:260px;width:1160px;height:620px;background:{S};transform:rotate(-2deg)"></div>'
       f'<div class="abs num" style="left:90px;top:300px;font-size:150px;color:#F6EFE3">2</div>'
       f'<div class="abs" style="left:90px;top:500px;font-size:104px;font-weight:700;line-height:1;color:#F6EFE3;max-width:900px">Habla en el coche o cocinando</div>{MAR}', "#EAF0E4")
i2b = (i2a[0].replace(MAR, '') +
       f'<div class="abs" style="left:0;width:1080px;top:1010px;text-align:center;font-size:78px;font-weight:700;line-height:1.1">Al lado, <span class="fosfo rosa">no enfrente</span>:<br>así se sueltan.</div>'
       f'<div class="abs" style="left:300px;top:1300px">{d.flecha(N, 160, 20)}</div>'
       f'<div class="abs mano" style="right:110px;top:1420px;font-size:70px;color:{R};transform:rotate(3deg)">sin mirarle a los ojos 😉</div>{MAR}', "#EAF0E4")
pantallas.append([(i2a, 1.2), (i2b, 4.8)])

# Idea 3: palabra enorme girada + círculo, emotiva
i3a = (f'<div class="abs num" style="left:80px;top:170px;font-size:140px;color:{R}">3</div>'
       f'<div class="abs" style="left:70px;top:380px;font-size:150px;font-weight:700;line-height:.95;transform:rotate(-3deg)">Escucha<br>sin arreglar</div>'
       f'<div class="abs" style="left:20px;top:330px">{d.circ(R, 720, 240, 8)}</div>{MAR}', "#F8E3D6")
i3b = (i3a[0].replace(MAR, '') +
       f'<div class="abs" style="left:110px;top:900px;font-size:66px;font-weight:500;line-height:1.2;max-width:860px">Primero: <b>«¿y cómo te sentiste?»</b><br>Los consejos, después.</div>'
       f'<div class="posit" style="right:90px;top:1250px;width:700px;background:#FFD9DF;transform:rotate(-2.5deg)"><div class="cinta" style="top:-24px;right:60px;transform:rotate(6deg)"></div>'
       f'<span class="mano" style="font-size:70px;line-height:1.05">a veces solo quieren que les escuches ❤️</span></div>{MAR}', "#F8E3D6")
pantallas.append([(i3a, 1.2), (i3b, 4.8)])

# Frase final: fondo oscuro, texto claro
f_a = (f'<div class="abs" style="left:80px;top:470px;font-size:110px;font-weight:700;line-height:1.02;color:#F6EFE3;max-width:900px">No necesitan una madre perfecta.</div>', N)
f_b = (f_a[0] + f'<div class="posit" style="left:110px;top:900px;width:860px;transform:rotate(2deg)"><span style="font-size:76px;font-weight:700;line-height:1.1">Necesitan una que tenga tiempo para <span class="fosfo">escucharles</span>.</span></div>'
       f'<div class="abs mano" style="left:120px;top:1380px;font-size:66px;color:{M};transform:rotate(-2deg)">este finde, prueba uno 🙌</div>', N)
pantallas.append([(f_a, 0.8), (f_b, 4.2)])

# Cierre con firma
c = (f'<div class="abs" style="left:0;width:1080px;top:560px;text-align:center;font-size:84px;font-weight:700;line-height:1.1">Sígueme para más ideas<br>para <span class="fosfo">educar en familia</span></div>'
     f'<div class="abs" style="left:470px;top:860px">{d.estrella(M, 90)}</div>'
     f'<div class="abs mano" style="right:150px;top:1030px;font-size:120px;color:{T};transform:rotate(-4deg)">— Sonina</div>'
     f'<div class="abs" style="left:0;width:1080px;top:1300px;text-align:center;font-size:54px;font-weight:700">@soninaeduca</div>', "#F6EFE3")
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
