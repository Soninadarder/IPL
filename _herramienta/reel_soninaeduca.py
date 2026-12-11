#!/usr/bin/env python3
"""Generador de reels de @soninaeduca (versión 11-12-2026, estilo humano).

Uso: python3 reel_soninaeduca.py SALIDA/ CONTENIDO.py [MUSICA.mp3 VOLUMEN]
  Sin música solo genera las diapositivas, la portada y el montaje en miniatura.
  CONTENIDO.py define la lista `pantallas` (usa N, T, M, S, R, d, MAR, que ya vienen dados).
Necesita carrusel.py (render + doodle, fuentes Fraunces + Caveat en base64) y fonts/ en la misma carpeta.
Cada pantalla = lista de estados (html, segundos). El último estado (pantalla completa) dura ≥ 4 s,
salvo la PORTADA: 1,5-2 s con movimiento (norma del 07-12-2026), con zoom más marcado.
Cambios 11-12: contenido en archivo aparte (el generador ya no se toca), portada corta con zoom de entrada 6 %.
"""
import sys, subprocess, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import carrusel; carrusel.ESTILO = "soninaeduca"  # letra propia de @soninaeduca
from carrusel import render, doodle as d

N = "#2B2A3F"; T = "#D9734E"; M = "#E8B04B"; S = "#7FA37A"; R = "#C9576B"
OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
MAR = '<div class="marca" style="right:70px;bottom:110px;font-size:34px">@soninaeduca</div>'

ctx = dict(N=N, T=T, M=M, S=S, R=R, d=d, MAR=MAR)
exec(pathlib.Path(sys.argv[2]).read_text(encoding="utf-8"), ctx)
pantallas = ctx["pantallas"]

estados = [e for p in pantallas for e, _ in p]
nombres = [f"p{i}_{j}" for i, p in enumerate(pantallas) for j in range(len(p))]
render(estados, OUT, 1080, 1920, "png", nombres)
render([pantallas[0][-1][0]], OUT, 1080, 1920, "jpg", ["portada"])
fin = [str(OUT / f"p{i}_{len(p)-1}.png") for i, p in enumerate(pantallas)]
subprocess.run(["ffmpeg", "-v", "error", "-y", *sum([["-i", f] for f in fin], []), "-filter_complex",
                "".join(f"[{k}:v]scale=270:480[s{k}];" for k in range(len(fin))) + "".join(f"[s{k}]" for k in range(len(fin))) +
                f"hstack=inputs={len(fin)}", str(OUT / "montaje.png")], check=True)
if len(sys.argv) < 4:
    sys.exit(0)

FPS = 30; TRS = [0.4, 0.4, 0.6, 0.4, 0.5, 0.5]
trans = ["fade", "slideleft", "zoomin", "slideup", "fade", "smoothright"]
clips, durs = [], []
for i, p in enumerate(pantallas):
    tr = TRS[i % len(TRS)] if i < len(pantallas) - 1 else 0
    lista = OUT / f"l{i}.txt"; lineas = []
    for j, (_, t) in enumerate(p):
        lineas += [f"file 'p{i}_{j}.png'", f"duration {t + (tr if j == len(p) - 1 else 0):.2f}"]
    lineas.append(f"file 'p{i}_{len(p)-1}.png'"); lista.write_text("\n".join(lineas))
    dur = sum(t for _, t in p) + tr; nfr = int(dur * FPS)
    if i == 0:   z = f"1.06-0.06*on/{nfr}"      # portada: zoom de salida rápido, movimiento desde el fotograma 1
    elif i % 2:  z = f"1+0.04*on/{nfr}"
    else:        z = f"1.04-0.04*on/{nfr}"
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
inputs += ["-i", sys.argv[3]]
fc.append(f"[{len(clips)}:a]atrim=0:{total:.2f},asetpts=PTS-STARTPTS,volume={sys.argv[4] if len(sys.argv) > 4 else 0.5},afade=t=in:d=1.0,afade=t=out:st={total-2.5:.2f}:d=2.5[a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc), "-map", prev, "-map", "[a]",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-r", str(FPS), "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "-t", f"{total:.2f}", str(OUT / "reel.mp4")], check=True)
print("duración", round(total, 2))
