"""画选经按钮的 18 张图，输出到 public/pics/。运行：python3 pics.py"""
from math import cos, sin, radians as rad
from pathlib import Path

G, GOLD, RED, BLUE, CREAM, PINK, LEAF = "#2f5545", "#d9a441", "#8c4434", "#2c4766", "#fbf3dc", "#e8a9a0", "#6f9a73"
W, H = 320, 220
def c(x, y, r, f, **k): return el("circle", cx=x, cy=y, r=r, fill=f, **k)
def e(x, y, a, b, f, **k): return el("ellipse", cx=x, cy=y, rx=a, ry=b, fill=f, **k)
def p(d, f="none", **k): return el("path", d=d, fill=f, **k)
def r(x, y, w, h, f, **k): return el("rect", x=x, y=y, width=w, height=h, fill=f, **k)
def el(t, **k): return f"<{t} " + " ".join(f'{a.replace("_","-")}="{round(v,1) if isinstance(v,float) else v}"' for a, v in k.items()) + "/>"
def line(d, s, w, **k): return p(d, stroke=s, stroke_width=w, stroke_linecap="round", stroke_linejoin="round", **k)
def g(body, x=0, y=0, rot=0, s=1): return f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s})">{body}</g>'
def petal(h, w, f, **k): return p(f"M0 0C{-w} {-h*.35:.1f} {-w*.7:.1f} {-h*.75:.1f} 0 {-h}C{w*.7:.1f} {-h*.75:.1f} {w} {-h*.35:.1f} 0 0Z", f, **k)
def lotus(x, y, s=1, a=PINK, b="#f6d5cc"):
    o = "".join(g(petal(62, 17, a), rot=t) for t in (-78, 78, -52, 52, -26, 26))
    o += "".join(g(petal(56, 16, b, stroke=a, stroke_width=1.5), rot=t) for t in (-62, 62, -36, 36, -13, 13))
    return g(o + petal(50, 17, CREAM, stroke=a, stroke_width=1.5), x, y, 0, s)
def flower(x, y, s=1, f=PINK, m=GOLD, n=6): return g("".join(g(petal(26, 10, f), rot=i*360/n) for i in range(n)) + c(0, 0, 6, m), x, y, 0, s)
def rays(x, y, a, b, n, f, w=2, start=0): return "".join(line(f"M{x+a*cos(t):.1f} {y+a*sin(t):.1f}L{x+b*cos(t):.1f} {y+b*sin(t):.1f}", f, w) for t in (rad(start+i*360/n) for i in range(n)))
def cloud(x, y, s=1, f=CREAM, o=1): return f'<g transform="translate({x} {y}) scale({s})" fill="{f}" opacity="{o}"><path d="M-46 12H46A13 13 0 0 0 40-12A20 20 0 0 0 8-22A22 22 0 0 0-30-10A12 12 0 0 0-46 12Z"/></g>'
def waves(y, f, n=3): return "".join(line("".join(f"M{x} {y+j*16}q10-8 20 0t20 0" for x in range(-20+(j%2)*30, 330, 62)), f, 3, opacity=.55) for j in range(n))

def vajra():
    end = line("M-9-22C-46-44-34-82-6-92", GOLD, 9) + line("M9-22C46-44 34-82 6-92", GOLD, 9) + p("M-7-20L-5-80L0-104L5-80L7-20Z", CREAM)
    end += "".join(g(petal(26, 9, GOLD), 0, -8, t) for t in (-50, 0, 50))
    return end + g(end, rot=180) + c(0, 0, 15, CREAM) + c(0, 0, 8, GOLD)
def pagoda():
    o = r(-70, 74, 140, 12, GOLD) + r(-58, 64, 116, 11, CREAM)
    for i, (w, y) in enumerate(((46, 34), (37, 2), (28, -28))):
        o += r(-w, y, 2*w, 30, CREAM) + p(f"M{-w-20} {y+3}Q{-w} {y-3} {-w+6} {y-13}H{w-6}Q{w} {y-3} {w+20} {y+3}Z", GOLD)
        o += p(f"M-8 {y+30}V{y+15}A8 8 0 0 1 8 {y+15}V{y+30}Z", RED)
    return o + line("M0-41V-78", GOLD, 5) + "".join(e(0, y, w, 3.5, GOLD) for y, w in ((-50, 13), (-59, 10), (-68, 7))) + c(0, -80, 6, CREAM)
def elephant():
    f = "#fffaf0"; k = "#cdbf9f"
    o = "".join(r(x, 30, 25, 52, k if i % 2 else f, rx=8) for i, x in enumerate((-62, -36, 8, 34)))
    o += e(-8, 8, 74, 45, f) + line("M-80 0q-14 18-8 38", k, 5)
    o += c(70, -18, 34, f) + line("M94-8C112 14 104 44 100 58q0 12 14 8", f, 17)
    o += "".join(line(f"M{84+i*4} {4+i*7}q14 {12-i*2} 30 {2-i*3}", GOLD, 4.5) for i in range(3))
    o += p("M52-42C22-50 18-8 40 14C60 10 64-20 52-42Z", k) + c(80, -24, 3.6, "#3a3226")
    o += p("M-44-32Q-8-46 28-32L22 20Q-8 30-38 20Z", RED) + line("M-41 10Q-8 20 25 10", GOLD, 4)
    return o + lotus(-8, -34, .62)

A = {}
A["xinjing"] = BLUE, c(160, 92, 70, CREAM) + waves(178, "#9db7cf") + lotus(160, 176, 1.35)
A["jingangjing"] = RED, rays(160, 110, 96, 190, 28, GOLD, 2) + c(160, 110, 88, "#a65a42") + g(vajra(), 160, 110, 40, .84)
A["dabeizhou"] = "#33596b", c(160, 110, 98, "#46707f") + "".join(g(petal(98*s, 13*s, f, stroke="#b98a3a", stroke_width=1.2) + e(0, -72*s, 5*s, 3.4*s, "#33596b"), 160, 110, i*360/n + off) for n, off, s, f in ((24, 0, 1, "#f1ddb0"), (18, 10, .78, CREAM)) for i in range(n)) + c(160, 110, 38, GOLD) + lotus(160, 130, .66)
A["amituojing"] = "#c98d3a", c(160, 66, 40, CREAM) + rays(160, 66, 50, 86, 24, CREAM, 2.5) + r(0, 138, 320, 82, "#2f6a68") + waves(158, "#9fd0c4") + lotus(62, 186, .8, "#6f94bd", "#c3d6e8") + lotus(128, 200, .8, GOLD, "#f4dc9c") + lotus(194, 186, .8, "#c65b4c", "#efb0a2") + lotus(260, 200, .8, "#cfc7b0", "#fffdf5")
A["pumenpin"] = "#4c7d79", c(160, 100, 82, "#6b9c95") + line("M160 104C168 60 196 34 236 40", "#24483a", 4) + line("M160 104C150 62 132 40 98 38", "#24483a", 4) + "".join(g(petal(30, 7, "#bfe0a8"), x, y, t) for x, y, t in ((172, 70, 120), (186, 52, 150), (204, 42, 170), (222, 39, 145), (236, 40, 105), (170, 74, 20), (190, 48, 40), (152, 72, -120), (140, 54, -150), (122, 42, -165), (104, 38, -150), (98, 38, -95), (148, 68, -25), (128, 46, -30))) + p("M148 98H172V112C172 124 194 132 194 160C194 184 180 196 160 196S126 184 126 160C126 132 148 124 148 112Z", CREAM) + r(142, 93, 36, 9, GOLD, rx=4) + line("M129 150Q160 162 191 150", GOLD, 4)
A["yaoshijing"] = "#1f4e8c", c(160, 104, 84, "#3a6fb2") + rays(160, 104, 90, 104, 32, "#a9c8ec", 3) + "".join(g(petal(58, 15, f, stroke="#3f6b4a", stroke_width=1.5) + line("M0-6V-46", "#3f6b4a", 1.8), 160, 110, t) for t, f in ((-62, LEAF), (62, LEAF), (-32, "#8fbd8a"), (32, "#8fbd8a"), (0, "#b5d6a4"))) + p("M104 108H216C216 152 192 172 160 172S104 152 104 108Z", GOLD) + r(98, 103, 124, 11, "#f0c56a", rx=5) + r(134, 170, 52, 10, GOLD, rx=4) + lotus(160, 206, .62) + line("M116 132Q160 150 204 132", CREAM, 3)
A["dizangjing"] = "#5a4a3a", c(118, 104, 74, "#77634c") + line("M118 96V214", "#e8cf9a", 9) + line("M118 98C70 88 72 34 118 26C164 34 166 88 118 98Z", GOLD, 8) + line("M118 26V98", GOLD, 5) + c(118, 20, 7, CREAM) + "".join(c(x, y, 13, "none", stroke=CREAM, stroke_width=4) for x, y in ((80, 88), (90, 104), (156, 88), (146, 104))) + rays(232, 118, 40, 56, 18, GOLD, 3) + c(232, 118, 32, CREAM) + p("M210 108Q218 94 234 94", "none", stroke=GOLD, stroke_width=4) + lotus(232, 186, .72)
A["lengyanzhou"] = "#6b3f5c", rays(160, 100, 98, 190, 28, "#93667f", 3) + line("M160 40V204", GOLD, 7) + p("M58 112C62 58 108 34 160 34S258 58 262 112Q236 98 211 112Q186 98 160 112Q134 98 109 112Q84 98 58 112Z", "#fffaf0") + "".join(line(f"M160 36Q{160+d*.72:.0f} 60 {160+d} 111", "#d8c9b0", 3) for d in (-51, 0, 51)) + "".join(line(f"M{x} 112V134", GOLD, 3) + c(x, 139, 6, GOLD) for x in (58, 109, 211, 262)) + c(160, 28, 8, GOLD)
A["lengyanjing"] = "#26405c", c(160, 62, 36, CREAM) + p("M0 132L56 72L98 112L134 88L176 132Z", "#3f6078") + p("M150 132L226 66L268 104L320 78V132Z", "#345269") + r(0, 130, 320, 90, "#1a2f47") + "".join(r(160-w, y, 2*w, 6, CREAM, rx=3, opacity=.85) for y, w in ((142, 14), (153, 32), (164, 38), (175, 34), (186, 24), (197, 12)))
A["fahuajing"] = "#a8662f", c(160, 104, 88, "#c4853f") + g(pagoda(), 160, 112) + cloud(58, 186, 1.1) + cloud(262, 186, 1.1)
A["huayanjing"] = "#7a3b52", line("".join(f"M{x} 0L{x+220} 220M{x+220} 0L{x} 220" for x in range(-240, 330, 80)), GOLD, 2, opacity=.7) + "".join(flower(x, y, 1.05 if (x+y) % 3 else 1.2, f) for x, y, f in [(40*i, 40*j-10+10, (PINK, CREAM, "#f0c56a")[(i+j//2) % 3]) for j in range(0, 7) for i in range(0, 9) if (i+j) % 2 == 0])
A["wuliangshou"] = "#c79b4b", c(160, 86, 84, "#dcb868") + p("M148 204C154 168 150 146 146 118H174C170 146 166 168 172 204Z", "#5a3f28") + "".join(c(x, y, q, f) for x, y, q, f in ((106, 98, 34, G), (214, 98, 34, G), (130, 62, 38, "#3d6b56"), (190, 62, 38, "#3d6b56"), (160, 92, 40, "#4b7d63"), (160, 42, 28, G))) + "".join(c(x, y, 6.5, f) for x, y, f in ((94, 92, CREAM), (118, 110, "#e06b55"), (124, 54, GOLD), (146, 78, CREAM), (160, 36, "#e06b55"), (176, 100, GOLD), (196, 58, CREAM), (212, 88, "#7fb4e0"), (228, 108, GOLD), (150, 114, "#7fb4e0"))) + e(160, 206, 120, 12, G)
A["guanjing"] = "#c9603c", rays(160, 134, 74, 230, 36, "#e58a52", 5) + c(160, 134, 64, "#ffd98a") + r(0, 136, 320, 84, "#5b2f45") + "".join(r(160-w, y, 2*w, 6, "#ffd98a", rx=3, opacity=.8) for y, w in ((146, 58), (160, 44), (174, 48), (188, 28), (202, 16))) + cloud(64, 56, .8, "#ffe9c4", .8) + cloud(258, 74, .7, "#ffe9c4", .8)
A["yuanjuejing"] = "#efe6cf", c(160, 110, 78, "none", stroke="#26302b", stroke_width=17) + c(160, 110, 52, GOLD) + c(160, 110, 40, "#f0cf86")
A["tanjing"] = "#3f5d50", c(160, 92, 74, GOLD) + c(160, 92, 62, "#e9f0e6") + p("M116 116A52 52 0 0 1 150 46", "none", stroke="#fff", stroke_width=9, stroke_linecap="round") + g(p("M0 30C-34 14-30-22 0-26C30-22 34 14 0 30L-3 50", LEAF) + line("M0-24V34M0-4L-16-12M0-4L16-12M0 10L-15 4M0 10L15 4", "#3f6b4a", 2.5), 168, 88, 14) + p("M132 162H188L206 200H114Z", "#7a4a2c") + r(100, 196, 120, 11, "#5a3520", rx=4)
A["badaren"] = "#7b3a2c", c(160, 110, 84, GOLD) + c(160, 110, 66, "#7b3a2c") + "".join(g(r(-5, -72, 10, 56, GOLD) + c(0, -92, 8, GOLD) + c(0, -46, 8, CREAM), 160, 110, i*45) for i in range(8)) + c(160, 110, 24, GOLD) + c(160, 110, 13, CREAM)
A["weimojing"] = "#5d7f9c", cloud(80, 46, 1.25) + cloud(236, 40, 1.4) + cloud(160, 30, 1) + "".join(flower(x, y, s, f, n=5) for x, y, s, f in ((60, 104, .9, PINK), (118, 88, .7, CREAM), (170, 112, 1, "#f0c56a"), (228, 92, .8, PINK), (276, 122, .9, CREAM), (92, 156, .8, "#f0c56a"), (146, 172, .9, PINK), (212, 160, .9, CREAM), (262, 184, .8, "#f0c56a"), (40, 190, .8, CREAM), (180, 204, .6, PINK)))
A["xingyuanpin"] = "#55795f", c(160, 100, 86, "#739a7c") + e(160, 196, 130, 12, "#3c5a47") + g(elephant(), 146, 112)

out = Path(__file__).parent / "public/pics"
out.mkdir(parents=True, exist_ok=True)
for k, (bg, body) in A.items():
    (out / f"{k}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{r(0,0,W,H,bg)}{body}</svg>\n')
print(len(A))
