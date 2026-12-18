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

# (pantalla, estado) -> segundos · reel mié 23-12: Lo que la IA no puede hacer por ti (felicitación)
R = "#B5524A"; CR = "#F6EFE3"
def belen(w=760):
    # nacimiento dibujado a mano (SVG): estrella, establo, María, José y el Niño en el pesebre
    g = M; c = CR
    return f"""<svg width="{w}" height="{w*0.95:.0f}" viewBox="0 0 400 380">
<g fill="none" stroke-linecap="round" stroke-linejoin="round">
<path d="M200 18 L206 40 L228 42 L210 55 L217 77 L200 64 L183 77 L190 55 L172 42 L194 40 Z" fill="{g}" stroke="{g}" stroke-width="3"/>
<path d="M200 82 L200 104 M178 86 L168 100 M222 86 L232 100" stroke="{g}" stroke-width="3" opacity=".7"/>
<path d="M40 190 L200 112 L362 192" stroke="{c}" stroke-width="7"/>
<path d="M66 178 L64 352 M336 180 L338 352" stroke="{c}" stroke-width="6"/>
<path d="M30 354 C 120 348, 280 358, 372 352" stroke="{c}" stroke-width="5"/>
<path d="M150 296 L250 296 L238 330 L162 330 Z" stroke="{g}" stroke-width="5"/>
<path d="M160 330 L150 352 M240 330 L250 352" stroke="{g}" stroke-width="5"/>
<ellipse cx="200" cy="288" rx="38" ry="14" fill="{c}" stroke="{c}" stroke-width="3"/>
<circle cx="174" cy="282" r="11" fill="{c}" stroke="{c}"/>
<circle cx="174" cy="282" r="20" stroke="{g}" stroke-width="3" opacity=".8"/>
<path d="M112 352 C 100 300, 104 262, 128 244 C 146 232, 156 250, 150 272 C 160 300, 158 330, 150 352" fill="#8FA3C9" stroke="{c}" stroke-width="4"/>
<circle cx="132" cy="232" r="15" fill="{c}" stroke="{c}"/>
<path d="M116 226 C 120 206, 148 206, 150 230 C 150 250, 140 262, 128 266" stroke="#8FA3C9" stroke-width="7"/>
<path d="M288 352 C 296 300, 296 248, 276 226 C 258 214, 246 232, 252 256 C 240 296, 246 330, 252 352" fill="#C98A5A" stroke="{c}" stroke-width="4"/>
<circle cx="272" cy="212" r="15" fill="{c}" stroke="{c}"/>
<path d="M306 352 L312 176" stroke="{c}" stroke-width="5"/>
<path d="M312 176 C 318 168, 326 172, 322 182" stroke="{c}" stroke-width="5"/>
</g></svg>"""

pantallas = []
p1a = (f'<div class="abs mano" style="left:90px;top:330px;font-size:84px;color:{T};transform:rotate(-3deg)">esta Navidad…</div><div class="abs" style="left:80px;top:470px;font-size:140px;font-weight:700;line-height:.95;letter-spacing:-.02em">Lo que la IA<br><span class="fosfo">no puede</span><br>hacer por ti</div>{MAR}', "#F6EFE3")
p1b = (p1a[0].replace(MAR, '') + f'<div class="abs mano" style="left:90px;top:1110px;font-size:84px;color:{N};transform:rotate(-2deg)">3 cosas que<br>son solo tuyas 👇</div><div class="abs" style="left:640px;top:1320px">{d.flecha(T, 170, 30)}</div><div class="abs" style="right:90px;top:180px">{d.estrella(M, 120)}</div>{MAR}', "#F6EFE3")
pantallas.append([(p1a, 0.5), (p1b, 1.4)])
for n, preg, resp, nota, fondo, color, rot in [
    (1, "Desconectar", "Ni siquiera con el mejor prompt.", "cierra el portátil 🌙", "#F3E6D3", "#C08A1E", -1.5),
    (2, "Escuchar a los tuyos", "Sin mirar el reloj. Sin prisa.", "la sobremesa no se automatiza", "#EAF0E4", S, 1.2),
    (3, "Recordar por qué", "Elegiste ser docente por personas, no por informes.", "y eso no lo hace ninguna IA ✨", "#F8E3D6", T, -2),
]:
    a, b = idea(n, preg, resp, nota, fondo, color, rot)
    pantallas.append([(a, 0.7), (b, 5.3)])
f_a = (f'<div class="abs" style="left:0;top:0;width:1080px;height:1920px;background:{N}"></div>'
       f'<div class="abs" style="left:160px;top:250px">{belen(760)}</div>', N)
f_b = (f_a[0] + f'<div class="abs" style="left:80px;top:1050px;font-size:120px;font-weight:700;line-height:1;color:{CR};transform:rotate(-1deg)">Feliz Navidad,<br><span class="mano" style="color:{M};font-size:130px">claustro</span></div>'
       f'<div class="abs" style="left:84px;top:1360px;font-size:56px;line-height:1.3;color:{CR}">Nos vemos en enero.</div>'
       f'<div class="abs mano" style="left:84px;top:1470px;font-size:64px;color:{M};transform:rotate(-2deg)">— Sonina · IPL</div>'
       f'<div class="marca" style="left:80px;bottom:120px;font-size:40px;color:{CR}">@ipl.iaeducacion</div>', N)
pantallas.append([(f_a, 0.8), (f_b, 4.2)])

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
