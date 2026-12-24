#!/usr/bin/env python3
from pathlib import Path
INK = '#4a3833'
ANIMALS = {
    'cat': dict(fur='#e6dbe2', shade='#cbbac8', inner='#c6b5c3', top='#a9c8f0', line='#87ace0', hem='#6f80b5'),
    'rabbit': dict(fur='#fbebe0', shade='#ecd0c3', inner='#f9a99d', top='#f8aebd', line='#fff', hem=None),
    'bear': dict(fur='#b07d59', shade='#9a6a49', inner='#d09a72', top='#f6d488', line='#e6bd68', hem='#7a5a48'),
    'penguin': dict(fur='#6b6270', shade='#59515e', inner=None, top=None, line=None, hem=None),
}
def ears(k, c):
    if k == 'cat':
        return ''.join(f'<g transform="translate({x} 0) scale({s} 1)"><path d="M-54 72Q-52 32-46 21Q-42 14-35 20L-6 48Z" fill="{c["fur"]}"/><path d="M-46 58Q-45 38-42 31Q-39 28-35 33L-22 47Z" fill="{c["inner"]}"/></g>' for x, s in ((80, 1), (80, -1)))
    if k == 'rabbit':
        return ''.join(f'<g transform="translate({x} 34) rotate({r})"><rect x="-15" y="-32" width="30" height="76" rx="15" fill="{c["fur"]}"/><rect x="-6" y="-20" width="12" height="52" rx="6" fill="{c["inner"]}"/></g>' for x, r in ((61, -7), (99, 7)))
    if k == 'bear':
        return ''.join(f'<circle cx="{x}" cy="54" r="21" fill="{c["fur"]}"/><circle cx="{x}" cy="55" r="12" fill="{c["inner"]}"/>' for x in (40, 120))
    return ''
def face(k, up):
    e, m = (102, 114) if k in ('cat', 'rabbit') else (100, 112)
    line = f'fill="none" stroke="{INK}" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"'
    eyes = ''.join(f'<path d="M{x-8} {e+3}Q{x} {e-7} {x+8} {e+3}" {line}/>' if up else f'<path d="M{x-8} {e-2}Q{x} {e+6} {x+8} {e-2}" {line}/>' for x in (54, 106))
    out = ''
    if k == 'bear': out += '<ellipse cx="80" cy="113" rx="17" ry="13" fill="#fff3e6"/>'
    if k == 'penguin': return eyes + '<ellipse cx="80" cy="110" rx="15" ry="8.500" fill="#f7b63d"/><ellipse cx="77" cy="107" rx="7" ry="2.500" fill="#ffd06f"/>'
    if k == 'bear': out += f'<ellipse cx="80" cy="107" rx="5" ry="3.600" fill="{INK}"/>'
    if k == 'rabbit': out += ''.join(f'<ellipse cx="{x}" cy="113" rx="9" ry="6.500" fill="#f8b4b0"/>' for x in (38, 122))
    out += f'<path d="M72 {m-1}H88Q87 {m+11} 80 {m+11}Q73 {m+11} 72 {m-1}Z" fill="{INK}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/><path d="M75.500 {m+8}Q80 {m+4} 84.500 {m+8}Q80 {m+12} 75.500 {m+8}" fill="#f08a8a"/>' if up else f'<path d="M69 {m}Q69 {m+6} 74.500 {m+6}Q80 {m+6} 80 {m}Q80 {m+6} 85.500 {m+6}Q91 {m+6} 91 {m}" {line}/>'
    return eyes + out
def draw(k, up):
    c = ANIMALS[k]; skin = c['fur']; o = ''
    foot = '#f7b63d' if k == 'penguin' else c['shade']
    o += ''.join(f'<ellipse cx="{x}" cy="181" rx="{18 if k == "penguin" else 13}" ry="{6 if k == "penguin" else 7}" fill="{foot}"/>' for x in ((64, 96) if k == 'penguin' else (67, 93)))
    if not up: o += ''.join(f'<ellipse cx="{x}" cy="157" rx="11" ry="12" fill="{skin}"/>' for x in (43, 117))
    if k == 'penguin': o += f'<path d="M52 136H108Q114 160 109 174Q80 184 51 174Q46 160 52 136Z" fill="{skin}"/><ellipse cx="80" cy="162" rx="19" ry="17" fill="#fff6ea"/>'
    elif k == 'rabbit': o += f'<path d="M54 138H106L114 171Q80 180 46 171Z" fill="{c["top"]}"/><path d="M46 171Q80 180 114 171" fill="none" stroke="#fff" stroke-width="3.600" stroke-linecap="round"/>'
    else:
        o += f'<path d="M52 162H108Q109 172 105 178Q92 183 80 178Q68 183 55 178Q51 172 52 162Z" fill="{c["hem"]}"/><path d="M50 138H110Q113 154 110 169Q80 175 50 169Q47 154 50 138Z" fill="{c["top"]}"/>'
        if k == 'cat': o += ''.join(f'<path d="M50 {y}Q80 {y+5} 110 {y}" fill="none" stroke="{c["line"]}" stroke-width="3"/>' for y in (147, 155, 163)) + '<path d="M50 169Q80 175 110 169" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"/>'
        else: o += f'<path d="M66 156H94L98 168H62Z" fill="{c["line"]}" stroke="{c["line"]}" stroke-width="3" stroke-linejoin="round"/>'
    o += ears(k, c)
    if k == 'penguin': o += f'<ellipse cx="80" cy="94" rx="63" ry="47" fill="{skin}"/><path d="M80 84C70 60 27 62 26 100C26 124 48 137 80 137C112 137 134 124 134 100C133 62 90 60 80 84Z" fill="#fff6ea"/>'
    else: o += f'<path d="M80 {48 if k != "rabbit" else 58}C122 {48 if k != "rabbit" else 58} 142 72 142 101C142 128 118 141 80 141C42 141 18 128 18 101C18 72 38 {48 if k != "rabbit" else 58} 80 {48 if k != "rabbit" else 58}Z" fill="{skin}"/>'
    o += face(k, up)
    if k == 'penguin': o += '<path d="M54 137Q80 150 106 137L105 146Q80 158 55 146Z" fill="#f28672" stroke="#f28672" stroke-width="3" stroke-linejoin="round"/><path d="M89 149l10-3 2 17-10 2z" fill="#e87461" stroke="#e87461" stroke-width="3" stroke-linejoin="round"/>'
    if k == 'rabbit': o += '<path d="M80 55Q66 43 60 50Q57 57 61 64Q68 67 80 57Q92 67 99 64Q103 57 100 50Q94 43 80 55Z" fill="#ef7f95"/><circle cx="80" cy="56" r="5" fill="#d9647c"/>'
    if up: o += ''.join(f'<ellipse cx="{x}" cy="140" rx="10" ry="12" fill="{skin}" stroke="{c["shade"]}" stroke-width="2" transform="rotate({r} {x} 140)"/>' for x, r in ((38, -25), (122, 25)))
    return o
W, H = 160, 190
body = ''.join(f'<svg x="{i*W}" y="{j*H}" width="{W}" height="{H}">{draw(k, up)}</svg>' for j, k in enumerate(ANIMALS) for i, up in enumerate((0, 1)))
(Path(__file__).resolve().parent.parent / 'src/crew.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*2}" height="{H*4}" viewBox="0 0 {W*2} {H*4}">{body}</svg>', encoding='utf-8')
