#!/usr/bin/env python3
"""Dependency-free SVG chart generators for the VC Fluency handbook.

Every chart is inline SVG that inherits the page theme via the .chart CSS
classes defined in index.html (colours from CSS custom properties), scales
responsively (viewBox + width:100%), and carries <title>/<desc> for a11y.
No runtime library, no external requests.
"""

W, H = 640, 360
ML, MR, MT, MB = 60, 20, 28, 52
PW = W - ML - MR
PH = H - MT - MB
X0, Y0 = ML, MT
X1, Y1 = ML + PW, MT + PH


def _esc(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def _head(title, desc):
    return (
        f'<svg class="chart" viewBox="0 0 {W} {H}" role="img" '
        f'preserveAspectRatio="xMidYMid meet">'
        f'<title>{_esc(title)}</title><desc>{_esc(desc)}</desc>'
    )


def _fmt(v):
    if v == int(v):
        return str(int(v))
    return f"{v:.1f}"


def _nice_ticks(lo, hi, n=4):
    span = hi - lo
    if span == 0:
        span = 1
    raw = span / n
    import math
    mag = 10 ** math.floor(math.log10(raw))
    for m in (1, 2, 2.5, 5, 10):
        if raw <= m * mag:
            step = m * mag
            break
    else:
        step = 10 * mag
    start = math.floor(lo / step) * step
    ticks = []
    v = start
    while v <= hi + step * 0.001:
        if v >= lo - step * 0.001:
            ticks.append(round(v, 6))
        v += step
    return ticks


def _yscale(lo, hi):
    def y(v):
        return Y1 - (v - lo) / (hi - lo) * PH
    return y


def figure(svg, caption):
    return f'<figure class="fig">{svg}<figcaption>{caption}</figcaption></figure>'


# ---------------------------------------------------------------- line chart
def line_chart(series, xlabels, title, desc, yfmt=_fmt, ylab="", ymin=None, ymax=None):
    """series: list of dicts {name, cls (l1/l2/l3), pts:[y...]}; x is index of xlabels."""
    allv = [v for s in series for v in s["pts"]]
    lo = min(allv) if ymin is None else ymin
    hi = max(allv) if ymax is None else ymax
    if lo == hi:
        hi = lo + 1
    ticks = _nice_ticks(lo, hi)
    lo, hi = min(lo, ticks[0]), max(hi, ticks[-1])
    y = _yscale(lo, hi)
    n = len(xlabels)
    def x(i):
        return X0 + (PW * i / (n - 1) if n > 1 else PW / 2)
    out = [_head(title, desc)]
    # gridlines + y ticks
    for t in ticks:
        yy = y(t)
        out.append(f'<line class="grid" x1="{X0}" y1="{yy:.1f}" x2="{X1}" y2="{yy:.1f}"/>')
        out.append(f'<text class="tk" x="{X0-8:.1f}" y="{yy+4:.1f}" text-anchor="end">{_esc(yfmt(t))}</text>')
    # zero line if range crosses zero
    if lo < 0 < hi:
        yz = y(0)
        out.append(f'<line class="zero" x1="{X0}" y1="{yz:.1f}" x2="{X1}" y2="{yz:.1f}"/>')
    # x labels
    for i, lab in enumerate(xlabels):
        out.append(f'<text class="tk" x="{x(i):.1f}" y="{Y1+18:.1f}" text-anchor="middle">{_esc(lab)}</text>')
    # series
    for s in series:
        pts = " ".join(f"{x(i):.1f},{y(v):.1f}" for i, v in enumerate(s["pts"]))
        out.append(f'<polyline class="{s["cls"]}" points="{pts}"/>')
        dotcls = s["cls"].replace("l", "s")
        for i, v in enumerate(s["pts"]):
            out.append(f'<circle class="{dotcls}" cx="{x(i):.1f}" cy="{y(v):.1f}" r="3.2"/>')
    # axis lines
    out.append(f'<line class="axis" x1="{X0}" y1="{Y0}" x2="{X0}" y2="{Y1}"/>')
    out.append(f'<line class="axis" x1="{X0}" y1="{Y1}" x2="{X1}" y2="{Y1}"/>')
    if ylab:
        out.append(f'<text class="axlbl" x="{X0-46}" y="{MT-12}" text-anchor="start">{_esc(ylab)}</text>')
    out.append(_legend(series))
    out.append("</svg>")
    return "".join(out)


def _legend(series, x=None):
    if len(series) < 2:
        return ""
    out = []
    cx = ML
    for s in series:
        sw = s["cls"].replace("l", "s") if s["cls"].startswith("l") else s["cls"]
        out.append(f'<rect class="{sw}" x="{cx}" y="{H-16}" width="11" height="11" rx="2"/>')
        out.append(f'<text class="lgd" x="{cx+16}" y="{H-6}">{_esc(s["name"])}</text>')
        cx += 16 + 9 * len(s["name"]) + 22
    return "".join(out)


# ------------------------------------------------------------- stacked bars
def stacked_bar(cats, series, title, desc, pct=True, yfmt=None):
    """cats: list of category labels. series: [{name,cls,vals:[per cat]}]. Stacks vals."""
    totals = [sum(s["vals"][i] for s in series) for i in range(len(cats))]
    hi = max(totals) if not pct else 100
    yfmt = yfmt or ((lambda v: f"{int(v)}%") if pct else _fmt)
    ticks = _nice_ticks(0, hi)
    y = _yscale(0, max(hi, ticks[-1]))
    out = [_head(title, desc)]
    for t in ticks:
        yy = y(t)
        out.append(f'<line class="grid" x1="{X0}" y1="{yy:.1f}" x2="{X1}" y2="{yy:.1f}"/>')
        out.append(f'<text class="tk" x="{X0-8:.1f}" y="{yy+4:.1f}" text-anchor="end">{_esc(yfmt(t))}</text>')
    n = len(cats)
    bw = PW / n * 0.56
    gap = PW / n
    for i, cat in enumerate(cats):
        cx = X0 + gap * (i + 0.5) - bw / 2
        acc = 0
        for s in series:
            v = s["vals"][i]
            if v <= 0:
                continue
            y_top = y(acc + v)
            h = y(acc) - y(acc + v)
            out.append(f'<rect class="{s["cls"]}" x="{cx:.1f}" y="{y_top:.1f}" width="{bw:.1f}" height="{h:.1f}"/>')
            if h > 16:
                out.append(f'<text class="val" x="{cx+bw/2:.1f}" y="{y_top+h/2+4:.1f}" text-anchor="middle">{_esc(yfmt(v))}</text>')
            acc += v
        out.append(f'<text class="tk" x="{cx+bw/2:.1f}" y="{Y1+18:.1f}" text-anchor="middle">{_esc(cat)}</text>')
    out.append(f'<line class="axis" x1="{X0}" y1="{Y0}" x2="{X0}" y2="{Y1}"/>')
    out.append(f'<line class="axis" x1="{X0}" y1="{Y1}" x2="{X1}" y2="{Y1}"/>')
    out.append(_legend(series))
    out.append("</svg>")
    return "".join(out)


# ------------------------------------------------------------- grouped bars
def grouped_bar(cats, series, title, desc, yfmt=_fmt, ylab=""):
    hi = max(v for s in series for v in s["vals"])
    ticks = _nice_ticks(0, hi)
    y = _yscale(0, max(hi, ticks[-1]))
    out = [_head(title, desc)]
    for t in ticks:
        yy = y(t)
        out.append(f'<line class="grid" x1="{X0}" y1="{yy:.1f}" x2="{X1}" y2="{yy:.1f}"/>')
        out.append(f'<text class="tk" x="{X0-8:.1f}" y="{yy+4:.1f}" text-anchor="end">{_esc(yfmt(t))}</text>')
    n = len(cats); k = len(series)
    group = PW / n
    bw = group * 0.72 / k
    for i, cat in enumerate(cats):
        gx = X0 + group * i + group * 0.14
        for j, s in enumerate(series):
            v = s["vals"][i]
            bx = gx + j * bw
            yt = y(v); h = Y1 - yt
            out.append(f'<rect class="{s["cls"]}" x="{bx:.1f}" y="{yt:.1f}" width="{bw*0.9:.1f}" height="{h:.1f}"/>')
        out.append(f'<text class="tk" x="{gx+ (bw*k)/2:.1f}" y="{Y1+18:.1f}" text-anchor="middle">{_esc(cat)}</text>')
    out.append(f'<line class="axis" x1="{X0}" y1="{Y0}" x2="{X0}" y2="{Y1}"/>')
    out.append(f'<line class="axis" x1="{X0}" y1="{Y1}" x2="{X1}" y2="{Y1}"/>')
    if ylab:
        out.append(f'<text class="axlbl" x="{X0-46}" y="{MT-12}">{_esc(ylab)}</text>')
    out.append(_legend(series))
    out.append("</svg>")
    return "".join(out)


# ------------------------------------------------------------------- funnel
def funnel(stages, title, desc):
    """stages: [(label, value)] top to bottom, decreasing."""
    top = stages[0][1]
    n = len(stages)
    rh = PH / n * 0.82
    gap = PH / n
    cx = W / 2
    maxw = PW * 0.62
    out = [_head(title, desc)]
    for i, (lab, val) in enumerate(stages):
        w_top = maxw * (val / top)
        nxt = stages[i + 1][1] if i + 1 < n else val * 0.72
        w_bot = maxw * (nxt / top)
        yt = MT + gap * i
        yb = yt + rh
        cls = ["s1", "s2", "s3", "s4"][i % 4]
        pts = f"{cx-w_top/2:.1f},{yt:.1f} {cx+w_top/2:.1f},{yt:.1f} {cx+w_bot/2:.1f},{yb:.1f} {cx-w_bot/2:.1f},{yb:.1f}"
        out.append(f'<polygon class="{cls}" points="{pts}" opacity="0.9"/>')
        out.append(f'<text class="val" x="{cx:.1f}" y="{(yt+yb)/2+4:.1f}" text-anchor="middle">{_esc("{:,}".format(val))}</text>')
        out.append(f'<text class="axlbl" x="{X0-4:.1f}" y="{(yt+yb)/2+4:.1f}" text-anchor="start">{_esc(lab)}</text>')
    out.append("</svg>")
    return "".join(out)
