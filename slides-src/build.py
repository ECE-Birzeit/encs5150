# Build a deck folder (project/deck.json, deck.css, slides/*.html) from a compact Python spec.
# usage: python3 build.py <spec.py> <outdir>   (normally run through make.sh)
import html, json, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))

JAVA_KW = r'\b(public|private|protected|static|final|class|extends|implements|new|return|if|else|void|int|long|boolean|try|catch|throw|throws|for|while|null|true|false|this|super|instanceof|interface|abstract|synchronized|import|package|float|double|String)\b'


def hl(code, lang):
    out = []
    # tokenise: comments, strings, rest
    pat = re.compile(r'(//[^\n]*|<!--.*?-->|"(?:[^"\\\n]|\\.)*")', re.S)
    pos = 0
    for m in pat.finditer(code):
        out.append(('t', code[pos:m.start()]))
        tok = m.group(0)
        out.append(('cm' if tok.startswith('//') or tok.startswith('<!--') else 'st', tok))
        pos = m.end()
    out.append(('t', code[pos:]))
    res = []
    for kind, s in out:
        e = html.escape(s, quote=False)
        if kind == 't':
            if lang == 'java':
                e = re.sub(JAVA_KW, r'<span class="kw">\1</span>', e)
            elif lang == 'xml':
                e = re.sub(r'([\w:]+)(=)', r'<span class="kw">\1</span>\2', e)
            res.append(e)
        else:
            res.append(f'<span class="{kind}">{e}</span>')
    return ''.join(res)


def block(b):
    k = b[0]
    if k == 'code':
        _, text, *rest = b
        o = rest[0] if rest else {}
        lang = o.get('lang', 'java')
        style = o.get('style', '')
        if 'size' in o:
            style += f';font-size:{o["size"]}px'
        return f'<pre class="code" style="{style}">{hl(text.strip(chr(10)), lang)}</pre>'
    if k == 'table':
        _, head, rows, *rest = b
        o = rest[0] if rest else {}
        widths = o.get('widths', [])
        size = o.get('size', 25)
        def wattr(i):
            return ' style="width:%s%%"' % widths[i] if i < len(widths) and widths[i] else ''
        h = ''.join('<th%s>%s</th>' % (wattr(i), c) for i, c in enumerate(head))
        body = ''
        for r in rows:
            hi = isinstance(r, dict)
            cells = r['cells'] if hi else r
            body += ('<tr style="background:#FCFBF8">' if hi else '<tr>') + ''.join('<td>%s</td>' % c for c in cells) + '</tr>'
        return f'<table class="grid" style="font-size:{size}px"><tr>{h}</tr>{body}</table>'
    if k == 'cards':
        _, cards, *rest = b
        o = rest[0] if rest else {}
        colors = {'green': ('#2E7D32', '#2E7D32'), 'blue': ('#0277BD', '#0277BD'), 'orange': ('#EF6C00', '#B65200'), 'soft': ('#4A544E', '#4A544E'), 'red': ('#C62828', '#C62828')}
        parts = []
        for c in cards:
            bar, tagc = colors[c.get('color', 'green')]
            inner = ''
            if c.get('tag'):
                inner += f'<p class="tag" style="color:{tagc}">{c["tag"]}</p>'
            if c.get('title'):
                inner += f'<h3>{c["title"]}</h3>'
            for x in c.get('blocks', []):
                inner += block(x)
            if c.get('body'):
                for para in ([c['body']] if isinstance(c['body'], str) else c['body']):
                    inner += f'<p class="body">{para}</p>'
            parts.append(f'<div class="card" style="border-top:10px solid {bar}">{inner}</div>')
        return f'<div class="cards" style="{o.get("style", "")}">' + ''.join(parts) + '</div>'
    if k == 'pts':
        _, items = b
        return '<div class="pts" style="flex:1">' + ''.join(f'<div class="pt"><p class="num">{i+1:02d}</p><p class="body">{t}</p></div>' for i, t in enumerate(items)) + '</div>'
    if k == 'defs':
        _, items = b
        return '<div class="pts" style="flex:1">' + ''.join(f'<div><h3>{t}</h3><p class="body">{d}</p></div>' for t, d in items) + '</div>'
    if k == 'split':
        _, left, right, *rest = b
        o = rest[0] if rest else {}
        w = o.get('w', 900)
        L = ''.join(block(x) for x in left)
        R = ''.join(block(x) for x in right)
        return (f'<div style="display:flex; gap:{o.get("gap", 56)}px; align-items:{o.get("align", "flex-start")}">'
                f'<div style="width:{w}px; flex:none; display:flex; flex-direction:column; gap:24px">{L}</div>'
                f'<div style="flex:1; min-width:0; display:flex; flex-direction:column; gap:24px">{R}</div></div>')
    if k in ('lead', 'body', 'small'):
        _, text, *rest = b
        o = rest[0] if rest else {}
        st = 'margin-top:auto' if o.get('bottom') else ''
        return f'<p class="{k}" style="{st}">{text}</p>'
    if k == 'raw':
        return b[1]
    raise ValueError(k)


def slide(s):
    sid = s['id']
    cls = s.get('cls', '')
    if s.get('kind') == 'cover':
        return f'''<section id="{sid}" class="dark" style="justify-content:flex-end; gap:32px">
<p class="eyebrow">{s["eyebrow"]}</p>
<h1 style="color:#F6F5F0">{s["title"]}</h1>
<p class="lead" style="width:1240px">{s["lead"]}</p>
<div style="display:flex; gap:16px; margin-top:24px"><div style="width:120px; height:12px; background:#2E7D32; border-radius:6px"></div><div style="width:120px; height:12px; background:#0277BD; border-radius:6px"></div><div style="width:120px; height:12px; background:#EF6C00; border-radius:6px"></div></div>
</section>'''
    if s.get('kind') == 'takeaways':
        rows = ''.join(f'<div class="agenda-row"><p class="agenda-num" style="color:#7FC98A">{i+1:02d}</p><p class="agenda-text" style="color:#F6F5F0; font-size:36px">{t}</p></div>' for i, t in enumerate(s['items']))
        return f'''<section id="{sid}" class="dark">
<div class="head"><p class="eyebrow">TAKEAWAYS</p><h2>{s.get("title", "Four things to remember")}</h2></div>
<div style="display:flex; flex-direction:column; gap:36px; margin-top:16px">{rows}</div>
</section>'''
    body = ''.join(block(x) for x in s['body'])
    return f'''<section id="{sid}" class="{cls}">
<div class="head"><p class="eyebrow">{s["eyebrow"]}</p><h2>{s["title"]}</h2></div>
{body}
</section>'''


def main():
    spec_path, outdir = sys.argv[1], sys.argv[2]
    ns = {}
    exec(open(spec_path).read(), ns)
    slides = ns['SLIDES']
    # alternate backgrounds automatically unless set
    n = 0
    for s in slides:
        if s.get('kind'):
            continue
        if 'cls' not in s:
            s['cls'] = 'alt' if n % 2 else ''
        n += 1
    if os.path.exists(outdir):
        shutil.rmtree(outdir)
    os.makedirs(os.path.join(outdir, 'project/slides'))
    shutil.copy(os.path.join(HERE, 'deck.css'), os.path.join(outdir, 'project/deck.css'))
    for s in slides:
        open(os.path.join(outdir, 'project/slides', s['id'] + '.html'), 'w').write(slide(s))
    json.dump({'v': 5, 'title': ns['TITLE'], 'cover': slides[0]['id'], 'order': [s['id'] for s in slides]},
              open(os.path.join(outdir, 'project/deck.json'), 'w'), indent=1)


main()
