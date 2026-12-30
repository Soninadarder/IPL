import sys, subprocess, pathlib; sys.path.insert(0, "/home/claude/insta")
from carrusel import render, doodle as d

N = "#1D2B4F"; T = "#D9734E"; M = "#E8B04B"; S = "#7FA37A"
OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
MAR = '<div class="marca" style="left:80px;bottom:120px;font-size:36px">@ipl.iaeducacion</div>'

def idea(n, preg, resp, nota, fondo, color, rot):
    base = (f'<div class="abs num" style="right:50px;top:150px;font-size:560px;color:{color};opacity:.85">{n}</div>'
            f'<div class="abs" style="left:80px;top:620px;font-size:112px;font-weight:700;line-height:1;max-width:900px;transform:rotate({rot}deg)">{preg}</div>')
    full = base + (f'<div class="posit" style="left:110px;top:1080px;width:860px;transform:rotate({-rot*1.5}deg)"><div class="cinta" style="top:-24px;left:320px;transform:rotate(-3deg)"></div>'
                   f'<span style="font-size:58px;font-weight:700;line-height:1.15">{resp}</span></div>'
                   f'<div class="abs mano" style="left:110px;top:1460px;font-size:66px;color:{color};transform:rotate(-2deg)">{nota}</div>')
    return [(base + MAR, fondo), (full + MAR, fondo)]

# (pantalla, estado) -> segundos · reel mié 6-1-2027: 3 propósitos con IA que sí vas a cumplir
CR = "#F6EFE3"; V = "#8C6BB1"
pantallas = []
p1a = (f'<div class="abs mano" style="left:90px;top:300px;font-size:84px;color:{T};transform:rotate(-3deg)">mañana, vuelta al cole…</div><div class="abs" style="left:80px;top:440px;font-size:140px;font-weight:700;line-height:.95;letter-spacing:-.02em">3 propósitos<br>con IA que<br><span class="fosfo">sí cumplirás</span></div>{MAR}', "#F6EFE3")
p1b = (p1a[0].replace(MAR, '') + f'<div class="abs mano" style="left:90px;top:1110px;font-size:84px;color:{N};transform:rotate(-2deg)">pocos y realistas 👇</div><div class="abs" style="left:640px;top:1260px">{d.flecha(T, 170, 30)}</div><div class="abs" style="right:90px;top:170px">{d.estrella(M, 120)}</div>{MAR}', "#F6EFE3")
pantallas.append([(p1a, 0.5), (p1b, 1.4)])
for n, preg, resp, nota, fondo, color, rot in [
    (1, "Un prompt guardado para corregir", "Con tu rúbrica. Siempre el mismo.", "guárdalo a mano en el móvil", "#F3E6D3", "#C08A1E", -1.5),
    (2, "Feedback más corto y a tiempo", "Un punto fuerte y un paso siguiente.", "el viernes te cuento cómo", "#EFE9F5", V, 1.2),
    (3, "Una tarde sin pantalla de trabajo", "Cada semana. Sin excepciones.", "la IA también sirve para esto ❤️", "#EAF0E4", S, -2),
]:
    a, b = idea(n, preg, resp, nota, fondo, color, rot)
    pantallas.append([(a, 0.7), (b, 5.3)])
f_a = (f'<div class="abs" style="left:0;top:0;width:1080px;height:1920px;background:{N}"></div>'
       f'<div class="abs" style="left:80px;top:500px;font-size:124px;font-weight:700;line-height:1;color:{CR}">Feliz 2027.</div>', N)
f_b = (f_a[0] + f'<div class="posit" style="left:120px;top:780px;width:840px;transform:rotate(-2.5deg)"><span style="font-size:84px;font-weight:700;line-height:1.1">Empezamos 🎒</span></div>'
       f'<div class="abs mano" style="left:90px;top:1150px;font-size:64px;color:{M};transform:rotate(-2deg)">¿con cuál te quedas?</div>'
       f'<div class="marca" style="left:80px;bottom:120px;font-size:40px;color:{CR}">@ipl.iaeducacion</div>', N)
pantallas.append([(f_a, 0.6), (f_b, 4.2)])

estados = [e for p in pantallas for e, _ in p]
nombres = [f"p{i}_{j}" for i, p in enumerate(pantallas) for j in range(len(p))]
render(estados, OUT, 1080, 1920, "png", nombres)
render([pantallas[0][1][0]], OUT, 1080, 1920, "jpg", ["portada"])

# un clip por pantalla con zoom lento (Ken Burns 4 %)
FPS = 30; TR = 0.5
clips, durs = [], []
for i, p in enumerate(pantallas):
    lista = OUT / f"l{i}.txt"
    lineas = []
    for j, (_, t) in enumerate(p):
        extra = TR if (i < len(pantallas) - 1 and j == len(p) - 1) else 0
        lineas += [f"file 'p{i}_{j}.png'", f"duration {t + extra:.2f}"]
    lineas.append(f"file 'p{i}_{len(p)-1}.png'")
    lista.write_text("\n".join(lineas))
    dur = sum(t for _, t in p) + (TR if i < len(pantallas) - 1 else 0)
    nfr = int(dur * FPS)
    zin = i % 2 == 0
    z = f"1+0.04*on/{nfr}" if zin else f"1.04-0.04*on/{nfr}"
    c = OUT / f"c{i}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lista),
                    "-vf", f"fps={FPS},scale=2160:3840,zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps={FPS},format=yuv420p",
                    "-frames:v", str(nfr), "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", str(c)], check=True)
    clips.append(c); durs.append(dur)

trans = ["fade", "slideleft", "zoomin", "slideup"]
inputs = sum([["-i", str(c)] for c in clips], [])
fc, prev, off = [], "[0:v]", 0
for i in range(1, len(clips)):
    off += durs[i - 1] - TR
    lab = f"[v{i}]"
    fc.append(f"{prev}[{i}:v]xfade=transition={trans[(i-1)%len(trans)]}:duration={TR}:offset={off:.2f}{lab}")
    prev = lab
total = sum(durs) - TR * (len(clips) - 1)
musica = sys.argv[2]
inputs += ["-i", musica]
fc.append(f"[{len(clips)}:a]atrim=0:{total:.2f},asetpts=PTS-STARTPTS,volume={sys.argv[3]},afade=t=in:d=1.5,afade=t=out:st={total-2.5:.2f}:d=2.5[a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc), "-map", prev, "-map", "[a]",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-r", str(FPS), "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "-t", f"{total:.2f}", str(OUT / "reel.mp4")], check=True)
print("duración", round(total, 2), [round(x, 2) for x in durs])
