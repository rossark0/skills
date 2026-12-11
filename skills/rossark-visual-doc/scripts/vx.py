"""Build helpers for rossark-visual-doc.

CLI:
    python3 vx.py build BODY.html OUT.html "Page title" [PARTS.py]

BODY.html is the page body (no <html>/<head>). It may use:
    {i:name}   an 18px ink icon from assets/icons.svg
    {is:name}  a 15px muted icon (for table cells, small labels)
    __NAME__   a placeholder filled from PARTS.py, which defines a dict PARTS = {"__NAME__": html}
               and can `from vx import line_chart, bars, range_bars, funnel`.

The build embeds Geist 400/500 (npm `geist`), the stylesheet, the icon sprite and the tabs script
into one self-contained HTML file.
"""
import base64, math, os, re, runpy, subprocess, sys, glob

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, '..', 'assets')


def ic(name, small=False):
    cls = 'ic sm' if small else 'ic'
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{name}"/></svg>'


# ---------- components ----------

def line_chart(points, x_labels, x_max, y_max, y_step, y_fmt=lambda v: f'${v}k', aria='Line chart',
               notes=(), min_width=560):
    """points: list of (x, value, label, pos). pos: 'above' | 'left' | 'right' | '' (no label).
    The last point gets a bigger dot (use it for the verified number).
    x_labels: list of (x, text). notes: list of (x, value, text) small gray annotations."""
    X = lambda m: 50 + m * (650 / x_max)
    Y = lambda v: 230 - v * (190 / y_max)
    g = []
    v = 0
    while v <= y_max:
        g.append(f'<line class="gt" x1="50" x2="700" y1="{Y(v):.1f}" y2="{Y(v):.1f}"/>'
                 f'<text class="ax" x="40" y="{Y(v)+4:.1f}" text-anchor="end">{y_fmt(v)}</text>')
        v += y_step
    for m, t in x_labels:
        g.append(f'<text class="ax" x="{X(m):.1f}" y="252" text-anchor="middle">{t}</text>')
    poly = ' '.join(f'{X(m):.1f},{Y(v):.1f}' for m, v, *_ in points)
    g.append(f'<polyline points="{poly}" fill="none" stroke="var(--ink)" stroke-width="2.2" stroke-linejoin="round"/>')
    for i, (m, v, lab, pos) in enumerate(points):
        last = i == len(points) - 1
        g.append(f'<circle cx="{X(m):.1f}" cy="{Y(v):.1f}" r="{5 if last else 3.5}" fill="var(--ink)"/>')
        if not lab:
            continue
        if pos == 'above':
            g.append(f'<text class="vl" x="{X(m):.1f}" y="{Y(v)-12:.1f}" text-anchor="middle">{lab}</text>')
        elif pos == 'right':
            g.append(f'<text class="vl" x="{X(m)+8:.1f}" y="{Y(v)+16:.1f}" text-anchor="start">{lab}</text>')
        else:
            g.append(f'<text class="vl" x="{X(m)-9:.1f}" y="{Y(v):.1f}" text-anchor="end">{lab}</text>')
    for m, v, t in notes:
        g.append(f'<text class="ax" x="{X(m):.1f}" y="{Y(v):.1f}" text-anchor="middle">{t}</text>')
    return (f'<div class="scroll"><div class="chart" style="min-width:{min_width}px">'
            f'<svg viewBox="0 0 720 262" role="img" aria-label="{aria}">' + ''.join(g) + '</svg></div></div>')


def bars(rows, sqrt=False):
    """rows: (label, value, shown_text, verified_bool). Verified = ink bar, otherwise mid gray."""
    mx = max(r[1] for r in rows)
    out = ['<div class="bars">']
    for label, v, shown, ver in rows:
        w = (math.sqrt(v) / math.sqrt(mx) if sqrt else v / mx) * 100
        c = '' if ver else ' c'
        out.append(f'<div class="bar"><span>{label}</span><div class="track"><div class="fillb{c}" style="width:{w:.1f}%"></div></div><span class="v">{shown}</span></div>')
    out.append('</div>')
    return ''.join(out)


def range_bars(rows, scale_max):
    """rows: (label, lo, hi, note, gray_bool). A floating segment from lo to hi."""
    out = ['<div class="bars">']
    for label, lo, hi, note, gray in rows:
        left = lo / scale_max * 100
        w = max((hi - lo) / scale_max * 100, 2.5)
        c = ' c' if gray else ''
        val = f'${lo}' if lo == hi else f'${lo}–{hi}'
        if note:
            val += f' <span class="small" style="color:var(--mute)">{note}</span>'
        out.append(f'<div class="rb"><span>{label}</span><div class="track"><div class="seg{c}" style="left:{left:.1f}%;width:{w:.1f}%"></div></div><span class="v">{val}</span></div>')
    out.append('</div>')
    return ''.join(out)


def funnel(aria, sources, land, steps, bottom, loop_label):
    """Vertical funnel diagram, 720 wide. Wrap it in <div class="scroll"><div class="fig">…</div></div>.
    sources: up to 8 (title, subtitle, icon) - two rows of four. Keep titles under ~20 chars.
    land: 1-3 lines (first is the name of the landing page).
    steps: list of (title, subtitle, side_lines_or_None) - numbered 1..n; side text sits to the right.
    bottom: exactly 3 (title, subtitle) outcomes (e.g. churn, alternative, loop); the 3rd is highlighted.
    loop_label: text on the dashed line from the 3rd outcome back up to the sources."""
    o = [f'<svg viewBox="0 0 720 HEIGHT" role="img" aria-label="{aria}" xmlns="http://www.w3.org/2000/svg">',
         '<defs><marker id="ah2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="m" d="M0 0L10 5L0 10z"/></marker></defs>',
         '<style>.b{fill:var(--fill)}.b2{fill:var(--fill2)}.n{font:500 13px Geist,system-ui,sans-serif;fill:var(--ink)}.s{font:400 12px Geist,system-ui,sans-serif;fill:var(--mute)}.k{font:500 15px Geist,system-ui,sans-serif;fill:var(--ink)}.l{stroke:var(--soft);stroke-width:1.5;fill:none}.d{stroke:var(--mid);stroke-width:1.5;fill:none;stroke-dasharray:4 4}.lab{font:500 12px Geist,system-ui,sans-serif;fill:var(--mute)}.m{fill:var(--mid)}</style>',
         '<text class="lab" x="0" y="13">Where people first see it</text>']
    icons = []  # drawn last so they sit on top of the boxes
    for i, (t, s, icn) in enumerate(sources):
        x = (i % 4) * 176; y = 24 + (i // 4) * 68
        o.append(f'<rect class="b" x="{x}" y="{y}" width="168" height="58" rx="10"/><text class="n" x="{x+36}" y="{y+23}">{t}</text><text class="s" x="{x+12}" y="{y+43}">{s}</text>')
        icons.append(f'<use href="#i-{icn}" x="{x+12}" y="{y+10}" width="17" height="17" style="color:var(--ink)"/>')
    rows_h = 24 + ((len(sources) + 3) // 4) * 68
    o.append(f'<path class="l" d="M8 {rows_h-2} Q8 {rows_h+10} 20 {rows_h+10} L676 {rows_h+10} Q688 {rows_h+10} 688 {rows_h-2}"/><path class="l" d="M348 {rows_h+10} L348 {rows_h+32}" marker-end="url(#ah2)"/>')
    ly = rows_h + 38
    o.append(f'<text class="lab" x="0" y="{ly+16}">Land</text><rect class="b2" x="140" y="{ly}" width="416" height="72" rx="12"/>')
    for j, line in enumerate(land):
        o.append(f'<text class="{"n" if j == 0 else "s"}" x="156" y="{ly+24+j*19}">{line}</text>')
    y = ly + 72
    for k, (t, s, side) in enumerate(steps, 1):
        o.append(f'<path class="l" d="M348 {y} L348 {y+22}" marker-end="url(#ah2)"/>')
        top = y + 26
        o.append(f'<text class="k" x="118" y="{top+32}" text-anchor="middle">{k}</text><rect class="b" x="140" y="{top}" width="416" height="56" rx="10"/>')
        o.append(f'<text class="n" x="156" y="{top+23}">{t}</text><text class="s" x="156" y="{top+43}">{s}</text>')
        for q, ln in enumerate(side or []):
            o.append(f'<text class="s" x="572" y="{top+23+q*18}">{ln}</text>')
        y = top + 56
    n0 = len(steps) + 1
    xs = [0, 240, 480]
    o.append(f'<path class="l" d="M300 {y} L108 {y+46}" marker-end="url(#ah2)"/><path class="l" d="M348 {y} L348 {y+46}" marker-end="url(#ah2)"/><path class="l" d="M396 {y} L588 {y+46}" marker-end="url(#ah2)"/>')
    by = y + 50
    for q, (t, s) in enumerate(bottom):
        cls = 'b2' if q == 2 else 'b'
        o.append(f'<rect class="{cls}" x="{xs[q]}" y="{by}" width="216" height="62" rx="10"/><text class="n" x="{xs[q]+14}" y="{by+24}">{n0+q}  {t}</text><text class="s" x="{xs[q]+14}" y="{by+45}">{s}</text>')
    top_y = rows_h + 18
    mid = (by + top_y) // 2
    o.append(f'<path class="d" d="M712 {by+31} L712 {top_y} L700 {top_y-6}" marker-end="url(#ah2)"/><text class="s" x="704" y="{mid}" text-anchor="end" transform="rotate(-90 704 {mid})">{loop_label}</text>')
    o += icons
    o.append('</svg>')
    return ''.join(o).replace('HEIGHT', str(by + 64))


# ---------- build ----------

def fonts():
    fd = None
    for c in glob.glob('/tmp/geist/package/dist/fonts/geist-sans/') + glob.glob(os.path.expanduser('~/geist/package/dist/fonts/geist-sans/')):
        fd = c
    if not fd:
        os.makedirs('/tmp/geist', exist_ok=True)
        subprocess.run('cd /tmp/geist && npm pack geist@latest >/dev/null 2>&1 && tar -xzf geist-*.tgz', shell=True, check=True)
        fd = '/tmp/geist/package/dist/fonts/geist-sans/'
    r = lambda f: base64.b64encode(open(fd + f, 'rb').read()).decode()
    return r('Geist-Regular.woff2'), r('Geist-Medium.woff2')


def build(body_path, out_path, title, parts_path=None):
    body = open(body_path).read()
    if parts_path:
        sys.path.insert(0, HERE)
        parts = runpy.run_path(parts_path).get('PARTS', {})
        for k, v in parts.items():
            body = body.replace(k, v)
    body = re.sub(r'\{i:([a-z]+)\}', lambda m: ic(m.group(1)), body)
    body = re.sub(r'\{is:([a-z]+)\}', lambda m: ic(m.group(1), True), body)
    left = re.findall(r'__[A-Z0-9_]+__', body)
    if left:
        sys.exit(f'Unfilled placeholders: {sorted(set(left))}')
    css = open(os.path.join(ASSETS, 'style.css')).read()
    f400, f500 = fonts()
    css = css.replace('__GEIST_400__', f400).replace('__GEIST_500__', f500)
    html = ('<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
            f'<title>{title}</title>\n<style>\n{css}\n</style>\n</head>\n<body>\n<div class="wrap">\n'
            + open(os.path.join(ASSETS, 'icons.svg')).read() + '\n' + body + '\n</div>\n<script>\n'
            + open(os.path.join(ASSETS, 'tabs.js')).read() + '\n</script>\n</body>\n</html>\n')
    open(out_path, 'w').write(html)
    print(out_path, len(html), 'bytes')


if __name__ == '__main__':
    if len(sys.argv) >= 5 and sys.argv[1] == 'build':
        build(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5] if len(sys.argv) > 5 else None)
    else:
        print(__doc__)
