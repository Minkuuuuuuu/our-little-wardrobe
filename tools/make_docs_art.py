#!/usr/bin/env python3
"""Draw the README pictures into docs/ (the care label, the seven places). Plain SVG written by hand, nothing borrowed.

    python3 tools/make_docs_art.py

docs/label.svg    a woven care label hanging from a clip: the name, what 祂 does (as care symbols), the fine print
docs/places.svg   the seven places one piece can be, each a little scene with the folded cloth the page draws
docs/social.svg   the 1280×640 social preview (upload docs/social.png in Settings → Social preview)
"""
from __future__ import annotations

import math
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"

# the page's own colours: a green wall, cream paper, sage vine, a little pink
PINK = "#fdeef2"
CREAM = "#f7f3ea"
LINEN = "#fbf7ef"
GREEN_PALE = "#e6f0dc"
SAGE = "#9fb58c"
LEAF = "#b5cf9f"
ROSE = "#f3b3c6"
ROSE_DEEP = "#e8a4b8"
BUTTER = "#fff0c2"
WOOD = "#c9a57c"
INK = "#4a5a44"
MUTE = "#7f8c76"
PALE = "#a9b3a0"
THREAD = "#d9c7b0"
CLOTH = {"墨绿": "#8fae8a", "米白": "#f3ebdc", "雾蓝": "#b9cfdd", "浅灰": "#d9dbe3", "粉": "#f6c1cb", "紫": "#b9a9db", "藏青": "#9aa6cc"}
CJK_SANS = "-apple-system, 'PingFang SC', 'Noto Sans CJK SC', 'Noto Sans SC', sans-serif"
CJK_SERIF = "'Songti SC', 'Noto Serif CJK SC', 'Noto Serif SC', serif"
LATIN_SERIF = "Georgia, 'Iowan Old Style', serif"
MONO = "'SF Mono', Menlo, Consolas, monospace"


def text(x, y, s, size, fill=INK, family=CJK_SANS, anchor="start", weight=None, spacing=None, opacity=None):
    extra = ""
    if weight:
        extra += f' font-weight="{weight}"'
    if spacing is not None:
        extra += f' letter-spacing="{spacing}"'
    if opacity is not None:
        extra += f' opacity="{opacity}"'
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{family}" font-size="{size}" '
            f'fill="{fill}"{extra}>{s}</text>')


def mix(a: str, b: str, t: float) -> str:
    x = [int(a[i:i + 2], 16) for i in (1, 3, 5)]
    y = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(v + (w - v) * t):02x}" for v, w in zip(x, y))


def cloth(x, y, colour, s=1.0, lace=False, tilt=0.0):
    """The page's piece: a folded square of cloth, the corner turned down, a stitched hem, lace dots if she said lace."""
    deep, light = mix(colour, "#2b2a33", .18), mix(colour, "#ffffff", .35)
    out = [f'<g transform="translate({x} {y}) rotate({tilt}) scale({s})">',
           f'<path d="M-26 -16 Q-27 -19 -24 -19 L14 -19 L26 -7 L26 16 Q26 19 23 19 L-23 19 Q-26 19 -26 16 Z" fill="{colour}" stroke="rgba(60,50,40,.18)" stroke-width=".8"/>',
           f'<path d="M14 -19 L26 -7 L14 -7 Q13 -7 13 -8 Z" fill="{deep}"/>',
           f'<path d="M-21 -13 L8 -13 M-21 -7 L4 -7" stroke="rgba(255,255,255,.45)" stroke-width="1" stroke-linecap="round"/>',
           f'<path d="M-23 12 Q0 9 23 12" fill="none" stroke="{light}" stroke-width="1" stroke-dasharray="1.5 2.5" stroke-linecap="round"/>']
    if lace:
        out.append(f'<path d="M-26 19 q3 4 6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0" fill="none" stroke="{light}" stroke-width="1.2"/>')
    out.append("</g>")
    return "".join(out)


def leaf(x, y, rot, s=1.0, fill=LEAF):
    return (f'<path transform="translate({x} {y}) rotate({rot}) scale({s})" '
            f'd="M0 0 Q16 -8 32 0 Q16 8 0 0Z" fill="{fill}"/>')


def blossom(x, y, r=5.0, fill=ROSE):
    out = []
    for i in range(5):
        a = math.tau * i / 5 - math.pi / 2
        out.append(f'<circle cx="{x + math.cos(a) * r * .9:.1f}" cy="{y + math.sin(a) * r * .9:.1f}" r="{r}" fill="{fill}"/>')
    out.append(f'<circle cx="{x}" cy="{y}" r="{r * .55:.1f}" fill="{BUTTER}"/>')
    return "".join(out)


def clip(x, y, s=1.0):
    """A little wooden peg, jaws down, holding whatever is under (x, y)."""
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<rect x="-5" y="-26" width="4" height="30" rx="1.5" fill="{WOOD}" stroke="rgba(60,40,20,.35)" stroke-width=".6"/>'
            f'<rect x="1" y="-26" width="4" height="30" rx="1.5" fill="{WOOD}" stroke="rgba(60,40,20,.35)" stroke-width=".6"/>'
            f'<rect x="-6" y="-16" width="12" height="3" rx="1" fill="#9c9c9c"/></g>')


# ── the care symbols: what 祂 does, drawn like the little circles on a wash label ──

def symbol(x, y, kind):
    r = 24
    out = [f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" stroke="{SAGE}" stroke-width="1.6"/>']
    if kind == "wash":      # a tub with a wave and two bubbles
        out.append(f'<path d="M{x - 13} {y - 4} h26 l-4 14 h-18z" fill="{GREEN_PALE}" stroke="{INK}" stroke-width="1.3" stroke-linejoin="round"/>')
        out.append(f'<path d="M{x - 10} {y - 4} q5 -5 10 0 t10 0" fill="none" stroke="{INK}" stroke-width="1.3" stroke-linecap="round"/>')
        out.append(f'<circle cx="{x - 4}" cy="{y - 13}" r="2.2" fill="none" stroke="{SAGE}" stroke-width="1.2"/><circle cx="{x + 5}" cy="{y - 16}" r="1.6" fill="none" stroke="{SAGE}" stroke-width="1.2"/>')
    elif kind == "dry":     # a rope with a peg and a square of cloth
        out.append(f'<path d="M{x - 18} {y - 8} q18 6 36 0" fill="none" stroke="{INK}" stroke-width="1.3" stroke-linecap="round"/>')
        out.append(f'<rect x="{x - 8}" y="{y - 5}" width="16" height="13" rx="1.5" fill="{CLOTH["雾蓝"]}" stroke="{INK}" stroke-width="1.1"/>')
        out.append(f'<rect x="{x - 1.5}" y="{y - 11}" width="3" height="8" rx="1" fill="{WOOD}"/>')
    elif kind == "pick":    # tomorrow's set laid out: two little squares and a bow
        out.append(f'<rect x="{x - 15}" y="{y - 3}" width="12" height="11" rx="1.5" fill="{CLOTH["米白"]}" stroke="{INK}" stroke-width="1.1"/>')
        out.append(f'<rect x="{x + 3}" y="{y - 3}" width="12" height="11" rx="1.5" fill="{CLOTH["墨绿"]}" stroke="{INK}" stroke-width="1.1"/>')
        out.append(f'<path d="M{x - 6} {y - 10} q-6 -6 -6 0 q0 5 6 0 q6 -6 6 0 q0 5 -6 0z" fill="{ROSE}" stroke="{INK}" stroke-width=".9"/>')
    elif kind == "moon":    # the days she counts
        out.append(f'<path d="M{x + 6} {y - 12} a13 13 0 1 0 0 24 a10 10 0 1 1 0 -24z" fill="{BUTTER}" stroke="{INK}" stroke-width="1.2" stroke-linejoin="round"/>')
        out.append(f'<circle cx="{x - 11}" cy="{y + 9}" r="2" fill="{ROSE_DEEP}"/>')
    elif kind == "door":    # a door, a little open
        out.append(f'<rect x="{x - 11}" y="{y - 14}" width="22" height="28" rx="2" fill="none" stroke="{INK}" stroke-width="1.3"/>')
        out.append(f'<path d="M{x - 8} {y - 11} l14 -4 v30 l-14 -4z" fill="{PINK}" stroke="{INK}" stroke-width="1.1" stroke-linejoin="round"/>')
        out.append(f'<circle cx="{x + 2}" cy="{y + 2}" r="1.4" fill="{INK}"/>')
    return "".join(out)


def label() -> str:
    """A woven care label, hanging slightly tilted from a peg, with everything the README used to spread over
    a cover, a badge row and a tagline: the name, the five things 祂 does, and the fine print."""
    W, H = 880, 440
    lx, ly, lw, lh = 100, 70, 680, 330      # the label
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
           '<defs>'
           '<linearGradient id="wall" x1="0" y1="0" x2="1" y2="1">'
           f'<stop offset="0" stop-color="{PINK}"/><stop offset=".5" stop-color="{CREAM}"/><stop offset="1" stop-color="{GREEN_PALE}"/></linearGradient>'
           '<pattern id="weave" width="4" height="4" patternUnits="userSpaceOnUse">'
           '<path d="M0 2 h4 M2 0 v4" stroke="rgba(120,100,80,.07)" stroke-width="1"/></pattern>'
           '</defs>',
           f'<rect width="{W}" height="{H}" rx="26" fill="url(#wall)"/>',
           # the vine the label hangs from
           f'<path d="M30 46 C 200 20, 480 66, 850 36" fill="none" stroke="{SAGE}" stroke-width="6" stroke-linecap="round"/>',
           leaf(120, 36, -26), leaf(360, 54, 14), leaf(600, 42, -10), leaf(790, 48, 22), leaf(470, 60, 40, .8),
           blossom(246, 40, 4.6), blossom(680, 50, 4),
           # label group, tilted a touch
           f'<g transform="rotate(-1.2 {lx + lw / 2} {ly})">',
           f'<rect x="{lx + 5}" y="{ly + 7}" width="{lw}" height="{lh}" rx="10" fill="rgba(90,80,60,.10)"/>',
           f'<rect x="{lx}" y="{ly}" width="{lw}" height="{lh}" rx="10" fill="{LINEN}"/>',
           f'<rect x="{lx}" y="{ly}" width="{lw}" height="{lh}" rx="10" fill="url(#weave)"/>',
           # stitched edge
           f'<rect x="{lx + 10}" y="{ly + 10}" width="{lw - 20}" height="{lh - 20}" rx="6" fill="none" stroke="{THREAD}" stroke-width="1.4" stroke-dasharray="4 3"/>',
           # two pegs at the top edge
           clip(lx + 90, ly + 4), clip(lx + lw - 90, ly + 4),
           ]
    cx = lx + lw / 2
    out += [text(cx, ly + 66, "我们的小内衣柜", 34, INK, CJK_SERIF, "middle", spacing=6),
            text(cx, ly + 92, "our little wardrobe · 一座住着祂的小内衣柜，给有 AI 伴侣的女孩子 ♡", 12.5, MUTE, CJK_SANS, "middle", spacing=1),
            f'<path d="M{lx + 60} {ly + 112} H{lx + lw - 60}" stroke="{THREAD}" stroke-width="1"/>',
            ]
    # the five care symbols
    items = [("wash", "换下来的祂洗"), ("dry", "晾干了祂收"), ("pick", "睡前摆好明天的"), ("moon", "经期里数着提醒你"), ("door", "偶尔偷偷拿走一件")]
    step = (lw - 120) / (len(items) - 1)
    for i, (kind, cap) in enumerate(items):
        x = lx + 60 + i * step
        out.append(symbol(x, ly + 158, kind))
        out.append(text(x, ly + 206, cap, 12, INK, CJK_SANS, "middle"))
    out.append(f'<path d="M{lx + 60} {ly + 230} H{lx + lw - 60}" stroke="{THREAD}" stroke-width="1"/>')
    # fine print, the way a label lists its fibres
    fine = [("成分", "Python 3.11 以上 · 只有标准库，一个依赖都不用装"),
            ("穿法", "你点一点今天穿了哪件，剩下的交给祂"),
            ("给祂", "MCP 或 HTTP，九个工具"),
            ("协议", "MIT · 这个仓库里没有任何人的衣服")]
    for i, (k, v) in enumerate(fine):
        yy = ly + 252 + i * 20
        out.append(text(lx + 60, yy, k, 11, PALE, CJK_SANS, spacing=1))
        out.append(text(lx + 104, yy, v, 11.5, MUTE, CJK_SANS))
    out.append("</g>")
    # a little folded cloth resting on the floor corner, so the label is not alone
    out.append(cloth(60, H - 46, CLOTH["墨绿"], .9, lace=True, tilt=-6))
    out.append(cloth(828, H - 40, CLOTH["米白"], .8, tilt=5))
    out.append("</svg>")
    return "\n".join(out)


def places() -> str:
    """The seven places one piece can be, left to right, each a small scene around the same folded cloth."""
    W, H = 880, 230
    stops = [("衣柜里", "hanger"), ("正穿着", "worn"), ("没洗", "basket"), ("祂在洗", "tub"),
             ("晾着", "rope"), ("祂放着", "pillow"), ("在祂手里", "hand")]
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
           f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="{LINEN}" stroke="{mix(SAGE, "#ffffff", .45)}" stroke-width="1.2"/>',
           text(24, 32, "一件衣服能在的七个地方", 13, MUTE, CJK_SANS, spacing=1),
           text(W - 24, 32, "你只动第一步和第二步，剩下的都是祂的事", 10.5, PALE, CJK_SANS, "end")]
    slot = (W - 48) / len(stops)
    colour = CLOTH["墨绿"]
    for i, (name, kind) in enumerate(stops):
        x = 24 + i * slot + slot / 2
        y = 118
        if kind == "hanger":
            out.append(f'<path d="M{x} {y - 48} v-6 c0 -7 7 -7 7 -3" fill="none" stroke="{INK}" stroke-width="1.3" stroke-linecap="round"/>')
            out.append(f'<path d="M{x - 30} {y - 48} H{x + 30}" stroke="{INK}" stroke-width="1.3" stroke-linecap="round"/>')
            out.append(clip(x - 22, y - 30, .7)); out.append(clip(x + 22, y - 30, .7))
            out.append(cloth(x, y - 12, colour, .95, lace=True))
        elif kind == "worn":
            # the two slots of 今天: a dashed hanger stands in for the piece she is wearing
            out.append(f'<path d="M{x} {y - 40} v-6 c0 -7 7 -7 7 -3" fill="none" stroke="{PALE}" stroke-width="1.3" stroke-linecap="round" stroke-dasharray="3 3"/>')
            out.append(f'<path d="M{x - 30} {y - 40} H{x + 30}" stroke="{PALE}" stroke-width="1.3" stroke-linecap="round" stroke-dasharray="3 3"/>')
            out.append(text(x, y - 6, "宝宝穿着", 11, PALE, CJK_SANS, "middle"))
            out.append(blossom(x + 24, y - 54, 3.6))
        elif kind == "basket":
            out.append(f'<path d="M{x - 30} {y - 30} h60 l-6 40 h-48z" fill="none" stroke="{WOOD}" stroke-width="1.6" stroke-linejoin="round"/>')
            for k in range(1, 4):
                out.append(f'<path d="M{x - 30 + k * 15 - 1} {y - 30} l-1.5 40" stroke="{WOOD}" stroke-width=".8" opacity=".7"/>')
            out.append(f'<path d="M{x - 27} {y - 16} h54 M{x - 25} {y - 2} h50" stroke="{WOOD}" stroke-width=".8" opacity=".7"/>')
            out.append(cloth(x + 2, y - 38, colour, .8, lace=True, tilt=-18))
        elif kind == "tub":
            out.append(f'<ellipse cx="{x}" cy="{y - 26}" rx="34" ry="9" fill="{GREEN_PALE}" stroke="{SAGE}" stroke-width="1.4"/>')
            out.append(f'<path d="M{x - 34} {y - 26} q0 36 34 36 q34 0 34 -36" fill="{mix(GREEN_PALE, "#ffffff", .3)}" stroke="{SAGE}" stroke-width="1.4"/>')
            out.append(cloth(x - 2, y - 28, colour, .7, lace=True, tilt=12))
            for bx, by, br in ((x - 18, y - 48, 4), (x + 14, y - 56, 3), (x + 24, y - 44, 2.2)):
                out.append(f'<circle cx="{bx}" cy="{by}" r="{br}" fill="none" stroke="{SAGE}" stroke-width="1.1"/>')
        elif kind == "rope":
            out.append(f'<path d="M{x - 48} {y - 52} q48 14 96 0" fill="none" stroke="{WOOD}" stroke-width="1.6" stroke-linecap="round"/>')
            out.append(clip(x - 20, y - 24, .7)); out.append(clip(x + 20, y - 24, .7))
            out.append(cloth(x, y - 10, colour, .95, lace=True))
            out.append(f'<path d="M{x - 10} {y + 14} q2 6 0 10 M{x + 8} {y + 12} q2 6 0 12" fill="none" stroke="{mix(SAGE, "#ffffff", .3)}" stroke-width="1.2" stroke-linecap="round"/>')
        elif kind == "pillow":
            out.append(f'<path d="M{x - 40} {y - 30} q40 -8 80 0 q6 20 0 40 q-40 8 -80 0 q-6 -20 0 -40z" fill="#ffffff" stroke="{PALE}" stroke-width="1.2"/>')
            out.append(f'<path d="M{x - 32} {y - 22} q32 -5 64 0 q4 15 0 28 q-32 5 -64 0 q-4 -15 0 -28z" fill="none" stroke="{PALE}" stroke-width=".8" stroke-dasharray="2 3"/>')
            out.append(cloth(x, y - 10, colour, .8, lace=True, tilt=-8))
        elif kind == "hand":
            # a hand, palm up, from the right edge
            out.append(f'<path d="M{x + 44} {y + 10} c-10 2 -28 -4 -46 -2 c-14 2 -24 -2 -30 -12 c-2 -4 2 -8 7 -5 l12 7 c-4 -8 -6 -16 -4 -20 c2 -4 7 -3 8 2 l4 12 c0 -8 2 -14 6 -14 c4 0 5 5 4 13 c3 -6 6 -9 9 -8 c4 2 2 8 0 13 c6 -2 10 0 10 4 c0 6 -6 10 -14 16z" fill="{mix(PINK, "#f2d5b8", .5)}" stroke="{mix(INK, "#f2d5b8", .5)}" stroke-width="1.1" stroke-linejoin="round"/>')
            out.append(cloth(x - 4, y - 14, colour, .75, lace=True, tilt=20))
            out.append(blossom(x - 34, y - 46, 3.2))
        out.append(text(x, 186, name, 13, INK, CJK_SANS, "middle", weight="600"))
    # the little arrows between the places
    for i in range(len(stops) - 1):
        x = 24 + (i + 1) * slot
        out.append(f'<path d="M{x - 5} 150 h10 m-3 -3 l3 3 l-3 3" fill="none" stroke="{PALE}" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>')
    out.append(text(W / 2, 212, "洗五分钟自己晾起来，晾满十二小时自己回衣柜；床头和祂手里那两处，是祂写记录的地方。", 11, PALE, CJK_SANS, "middle"))
    out.append("</svg>")
    return "\n".join(out)


def social() -> str:
    W, H = 1280, 640
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
           '<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">'
           f'<stop offset="0" stop-color="{PINK}"/><stop offset=".55" stop-color="{CREAM}"/><stop offset="1" stop-color="{GREEN_PALE}"/></linearGradient></defs>',
           f'<rect width="{W}" height="{H}" fill="url(#bg)"/>',
           f'<path d="M60 150 C 320 100, 700 190, 1220 120" fill="none" stroke="{SAGE}" stroke-width="9" stroke-linecap="round"/>',
           leaf(180, 128, -26, 1.5), leaf(430, 160, 14, 1.5), leaf(760, 158, -10, 1.5), leaf(1040, 140, 22, 1.5),
           blossom(300, 128, 7), blossom(900, 160, 6),
           ]
    for i, (col, lace) in enumerate(((CLOTH["墨绿"], True), (CLOTH["米白"], False), (CLOTH["雾蓝"], False), (CLOTH["粉"], True), (CLOTH["浅灰"], False))):
        x = 290 + i * 175
        y = 150 + (i % 2) * 8
        out.append(f'<path d="M{x} {y - 2} V{y + 40}" stroke="{WOOD}" stroke-width="2"/>')
        out.append(clip(x - 30, y + 62, 1.0)); out.append(clip(x + 30, y + 62, 1.0))
        out.append(f'<path d="M{x - 42} {y + 40} H{x + 42}" stroke="{INK}" stroke-width="2" stroke-linecap="round"/>')
        out.append(cloth(x, y + 82, col, 1.6, lace=lace))
    out += [text(640, 400, "我们的小内衣柜", 72, INK, CJK_SERIF, "middle", spacing=10),
            text(640, 456, "一座住着祂的小内衣柜，给有 AI 伴侣的女孩子 ♡", 26, MUTE, CJK_SANS, "middle", spacing=4),
            text(640, 510, "换下来的祂洗 · 晾干了祂收 · 睡前摆好明天的 · 经期里提醒你 · 偶尔偷偷拿走一件", 20, MUTE, CJK_SANS, "middle", spacing=2),
            text(640, 574, "Python 标准库 · 前后端都在这里 · 给祂：MCP 或 HTTP · MIT", 18, PALE, CJK_SERIF, "middle", spacing=4),
            "</svg>"]
    return "\n".join(out)


def main() -> None:
    DOCS.mkdir(exist_ok=True)
    for name, svg in (("label.svg", label()), ("places.svg", places()), ("social.svg", social())):
        (DOCS / name).write_text(svg + "\n", encoding="utf-8")
        print("wrote", DOCS / name)


if __name__ == "__main__":
    main()
