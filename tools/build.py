# Rebuilds index.html and projects/*.html from tools/content.json.   Run from the site folder:  python tools/build.py
import json, html, os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = json.load(open(os.path.join(R, 'tools', 'content.json'), encoding='utf8'))
e = html.escape
def fx(t):
    t = e(t)
    for a, b in [('tan(gamma/2) = cos(alpha) tan(q/2)', 'tan(γ/2) = cos α tan(q/2)'), ('V = 1/2 K n(n-1)(q^2 + gamma^2) and T = 1/2 I_eff q_dot^2', 'V = ½ K n(n−1)(q² + γ²) and T = ½ I<sub>eff</sub> q̇²'), ('alpha = 70 deg', 'α = 70°'),
                 ('1e-12', '10<sup>-12</sup>'), ('1.833e-5 kg m^2', '1.833×10<sup>-5</sup> kg m²'), ('2x2', '2×2'), ('3x3', '3×3'), ('4x4', '4×4'), ('6x6', '6×6'), ('n x n', 'n×n'), ('N m', 'N·m'), (' x ', ' × '), (' - ', ' – ')]:
        t = t.replace(a, b)
    return t
def dt(t): return e(t).replace(' - ', ' – ')
n = d['site']
def page(title, body, pre):
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title><meta name="description" content="Portfolio of {e(n['name'])}, {e(n['tagline'])}.">
<link rel="stylesheet" href="{pre}assets/css/style.css"></head><body>
<div class="bar"><div class="wrap"><a class="brand" href="{pre}index.html">{e(n['name'])}</a><nav><a href="{pre}index.html#about">About</a><a href="{pre}index.html#projects">Projects</a><a href="{pre}index.html#leadership">Leadership</a><a href="{pre}index.html#courses">Courses</a><a href="{pre}index.html#skills">Skills</a><a href="{pre}index.html#contact">Contact</a></nav></div></div>
{body}
<footer><div class="wrap">{e(n['name'])} · Indian Institute of Technology, Jodhpur</div></footer></body></html>'''
DOCS = {'ftcs': [('Heat equation report', 'documents/HEAT_EQUATION_REPORT_corrected.pdf'), ('Diffusion equation report', 'documents/DIFFUSION_EQUATION_REPORT_corrected.pdf')],
        'miura': [('Formulas, n×n', 'documents/miura_formulas_nxn.pdf'), ('Formulas, 2×2', 'documents/miura_formulas_2x2.pdf'), ('Formulas, 3×3', 'documents/miura_formulas_3x3.pdf'), ('Closure verification', 'documents/miura_closure_verification.pdf')]}
def frame_img(f, alt, pre): return f'<div class="frame"><img src="{pre}assets/{f}" alt="{e(alt)}" loading="lazy"></div>'
for pr in d['projects']:
    pre = '../'
    b = f'<div class="phead"><div class="wrap"><a class="back" href="../index.html#projects">← All projects</a><h1>{fx(pr["title"])}</h1><p class="role">{fx(pr["role"])}</p><p class="meta">{dt(pr["dates"])} · {e(", ".join(pr["tools"]))}</p>'
    b += '<div class="stats">' + ''.join(f'<div class="stat"><b>{e(v)}</b><span>{e(l)}</span></div>' for v, l in pr['stats']) + '</div></div></div>'
    b += f'<main class="wrap"><div class="body"><div><p class="lead">{fx(pr["summary"])}</p><ul>' + ''.join(f'<li>{fx(x)}</li>' for x in pr['bullets']) + '</ul></div><div>'
    docs = DOCS.get(pr['id'], [])
    if docs: b += '<p class="docs" style="margin-top:18px"><b>Documents</b><br>' + ''.join(f'<a href="../assets/{u}">{e(l)} (PDF)</a>' for l, u in docs) + '</p>'
    b += '</div></div>'
    if 'table' in pr:
        t = pr['table']; b += '<div class="scroll" style="margin-top:34px"><table><tr>' + ''.join(f'<th>{e(h)}</th>' for h in t['header']) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{e(c)}</td>' for c in r) + '</tr>' for r in t['rows']) + '</table></div>'
    if pr.get('media'): b += '<section class="blk"><h2>Figures</h2><div class="grid">' + ''.join(f'<figure class="f">{frame_img(m["file"], m["alt"], pre)}<figcaption>{fx(m["caption"])}</figcaption></figure>' for m in pr['media']) + '</div></section>'
    if pr.get('videos'): b += '<section class="blk"><h2>Animations</h2><div class="grid">' + ''.join(f'<figure class="f"><div class="frame"><video controls preload="none" muted playsinline src="../assets/{v["file"]}"></video></div><figcaption>{fx(v["caption"])}</figcaption></figure>' for v in pr['videos']) + '</div></section>'
    if pr['id'] == 'supra': b += '<section class="blk"><p class="lead">Photos of the chassis will be added here.</p></section>'
    b += '</main>'
    open(os.path.join(R, 'projects', pr['id'] + '.html'), 'w', encoding='utf8').write(page(pr['title'] + ' | ' + n['name'], b, pre))
a = d['about']; c = d['contact']
hero = f'''<div class="hero"><div class="wrap"><div><p class="kicker">Civil and Infrastructure Engineering · IIT Jodhpur</p><h1>{e(n["name"])}</h1>
<p class="sub">Structural analysis and finite element modelling of steel structures, and dynamic models of folding and vibrating systems.</p>
<div class="facts"><div><b>{e(n["cpi"])}</b><span>CPI</span></div><div><b>{len(d["projects"])}</b><span>projects</span></div><div><b>5</b><span>members led in the SAE SUPRA chassis team</span></div></div>
<a class="btn" href="#projects">See projects</a><a class="btn ghost" href="#contact">Contact</a></div>
<figure><img src="assets/images/miura/miura6.webp" alt="Animation of a 6 by 6 Miura-ori sheet folding"><figcaption>My simulation of a 6×6 Miura-ori sheet folding</figcaption></figure></div></div>'''
def card(p):
    cov = frame_img(p['cover'], p['title'], '') if p.get('cover') else f'<div class="frame"><div class="tile">{e(p["stats"][1][0])}<small>{e(p["stats"][1][1])}</small></div></div>'
    return f'<a class="card" href="projects/{p["id"]}.html">{cov}<div class="cbody"><p class="meta">{dt(p["dates"])}</p><h3>{fx(p["title"])}</h3><p class="sum">{fx(p["summary"].split(". ")[0].rstrip("."))}.</p><div class="chips">' + ''.join(f'<span>{e(t)}</span>' for t in p['tools']) + '</div><div class="more">View project →</div></div></a>'
b = hero + '<main class="wrap">'
b += f'<section class="blk" id="about"><h2>About</h2><div class="col"><p class="lead ink">{e(a["text"])}</p></div><div class="two" style="margin-top:20px">' + ''.join(f'<div>· {e(x)}</div>' for x in a['interests']) + '</div></section>'
b += '<section class="blk" id="projects"><h2>Projects</h2><div class="cards">' + ''.join(card(p) for p in d['projects']) + '</div></section>'
b += '<section class="blk" id="leadership"><h2>Leadership and activities</h2><div class="scroll"><table>' + ''.join(f'<tr><td><b>{fx(l["role"])}</b>, {fx(l["org"])}<br><span style="color:var(--mut);font-size:15px">{fx(l["text"])}</span></td><td style="white-space:nowrap;color:var(--mut)">{dt(l["dates"])}</td></tr>' for l in d['leadership']) + '</table></div></section>'
b += '<section class="blk" id="courses"><h2>Courses taken</h2><ul class="courses">' + ''.join(f'<li>{e(x)}</li>' for x in d['courses']) + '</ul></section>'
b += '<section class="blk" id="skills"><h2>Education and skills</h2><div class="scroll"><table class="edu">' + ''.join(f'<tr><td>{e(x["what"])}<br><span style="color:var(--mut);font-size:15px">{e(x["score"].replace("8.25","8.26"))}</span></td><td>{e(x["year"]).replace(" - "," – ")}</td></tr>' for x in d['education']) + '</table></div><div class="skills" style="margin-top:26px">' + ''.join(f'<b>{e(k)}</b><span>{e(v)}</span>' for k, v in d['skills'].items()) + '</div></section>'
b += f'<section class="blk" id="contact"><h2>Contact</h2><p>{e(c["phone"])}<br><a href="mailto:{e(c["email"])}">{e(c["email"])}</a><br><a href="mailto:{e(c["college_email"])}">{e(c["college_email"])}</a><br><a href="{e(c["linkedin"])}">LinkedIn</a></p></section></main>'
open(os.path.join(R, 'index.html'), 'w', encoding='utf8').write(page(n['title'], b, ''))
print('built')
