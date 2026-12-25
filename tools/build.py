# Rebuilds index.html and projects/*.html from tools/content.json.   Run from the site folder:  python tools/build.py
import json, html, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = json.load(open(os.path.join(R, 'tools', 'content.json'), encoding='utf8'))
e = html.escape
def tx(t):  # plain text with a few allowed tags
    t = e(t).replace(' - ', ' – ')
    for tag in ('sub', 'sup'): t = t.replace(f'&lt;{tag}&gt;', f'<{tag}>').replace(f'&lt;/{tag}&gt;', f'</{tag}>')
    return t
n = d['site']; c = d['contact']
CSS = open(os.path.join(R, 'assets', 'css', 'style.css'), encoding='utf8').read()  # style.css is copied into every page so styling never depends on file paths
def page(title, body, pre):
    nav = ''.join(f'<a href="{pre}index.html#{i}">{l}</a>' for i, l in [('about', 'About'), ('projects', 'Projects'), ('skills', 'Skills'), ('education', 'Education'), ('contact', 'Contact')])
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title><meta name="description" content="Portfolio of {e(n['name'])}, {e(n['tagline'])}.">
<meta name="color-scheme" content="light"><style>{CSS}</style></head><body>
<div class="bar"><div class="wrap"><a class="brand" href="{pre}index.html">{e(n['name'])}</a><nav>{nav}</nav></div></div>
{body}
<footer><div class="wrap">{e(n['name'])} · Indian Institute of Technology, Jodhpur</div></footer></body></html>'''
for i, p in enumerate(d['projects']):
    b = f'<div class="phead"><div class="wrap"><a class="back" href="../index.html#projects">← All projects</a><h1>{tx(p["title"])}</h1><p class="role">{tx(p["role"])}</p><p class="meta">{tx(p["dates"])} · {e(", ".join(p["tools"]))}</p></div></div><main class="wrap">'
    b += '<section class="blk"><h2>Overview</h2><div class="pbody">' + ''.join(f'<p>{tx(x)}</p>' for x in p['intro']) + '</div></section>'
    b += '<section class="blk"><h2>' + ('Work and results' if p['id'] not in ('supra', 'crack') else 'What I did') + '</h2><div class="pbody"><ul>' + ''.join(f'<li>{tx(x)}</li>' for x in p['did']) + '</ul></div>'
    if p.get('table'):
        t = p['table']; b += '<div class="scroll" style="margin-top:18px"><table><tr>' + ''.join(f'<th>{e(h)}</th>' for h in t['header']) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{e(x)}</td>' for x in r) + '</tr>' for r in t['rows']) + '</table></div>'
    b += '</section>'
    if p.get('media'): b += '<section class="blk"><h2>Figures</h2><div class="grid">' + ''.join(f'<figure class="f"><div class="frame"><img src="../assets/{m["file"]}" alt="{e(m["alt"])}" loading="lazy"></div><figcaption>{tx(m["caption"])}</figcaption></figure>' for m in p['media']) + '</div></section>'
    if p['id'] == 'supra': b += '<section class="blk"><p class="meta">Chassis photographs will be added here.</p></section>'
    if p.get('docs'): b += '<section class="blk"><h2>Documents</h2><p class="docs">' + ''.join(f'<a href="../assets/{u}">{tx(l)} (PDF)</a>' for l, u in p['docs']) + '</p></section>'
    b += '</main>'
    open(os.path.join(R, 'projects', p['id'] + '.html'), 'w', encoding='utf8').write(page(p['title'] + ' | ' + n['name'], b, '../'))
b = f'<div class="hero"><div class="wrap"><p class="kicker">Civil and Infrastructure Engineering · IIT Jodhpur</p><h1>{e(n["name"])}</h1><p class="sub">Structural analysis, finite element modelling and the dynamics of folding structures.</p><p class="links"><a href="#projects">Projects</a><a href="#skills">Skills</a><a href="#contact">Contact</a></p></div></div><main class="wrap">'
b += '<section class="blk" id="about"><h2>About me</h2><div class="col">' + ''.join(f'<p class="lead">{e(x)}</p>' for x in d['about']) + '</div></section>'
edu = '<section class="blk" id="education"><h2>Education</h2><table class="edu"><tr><th>Institution</th><th>Programme</th><th>Years</th><th>CGPA / Score</th></tr>' + ''.join(f'<tr><td>{e(x["school"])}</td><td>{e(x["degree"])}</td><td>{tx(x["year"])}</td><td class="sc{" main" if x.get("main") else ""}">{e(x["score"].replace("CGPA ",""))}</td></tr>' for x in d['education']) + '</table></section>'
b += '<section class="blk" id="projects"><h2>Projects</h2><div class="plist">' + ''.join(f'<a class="p" href="projects/{p["id"]}.html"><div class="num">{i+1:02d}</div><div><h3>{tx(p["title"])}</h3><p class="meta">{tx(p["dates"])} · {tx(p["role"])}</p><p class="sum">{tx(p["summary"])}</p><div class="chips">' + ''.join(f'<span>{e(t)}</span>' for t in p['tools']) + '</div></div></a>' for i, p in enumerate(d['projects'])) + '</div></section>'
b += '<section class="blk" id="skills"><h2>Skills</h2><div class="skills">' + ''.join(f'<b>{e(k)}</b><span>{e(v)}</span>' for k, v in d['skills'].items()) + '</div></section>'
b += edu
b += '<section class="blk" id="leadership"><h2>Leadership and activities</h2><div class="scroll"><table>' + ''.join(f'<tr><td><b>{tx(l["role"])}</b>, {tx(l["org"])}<br><span style="color:var(--mut);font-size:15px">{tx(l["text"])}</span></td><td style="white-space:nowrap;color:var(--mut)">{tx(l["dates"])}</td></tr>' for l in d['leadership']) + '</table></div></section>'
b += '<section class="blk" id="courses"><h2>Courses taken</h2><ul class="courses">' + ''.join(f'<li>{e(x)}</li>' for x in d['courses']) + '</ul></section>'
b += f'<section class="blk" id="contact"><h2>Contact</h2><p>{e(c["phone"])}<br><a href="mailto:{e(c["email"])}">{e(c["email"])}</a><br><a href="mailto:{e(c["college_email"])}">{e(c["college_email"])}</a><br><a href="{e(c["linkedin"])}">LinkedIn</a></p></section></main>'
open(os.path.join(R, 'index.html'), 'w', encoding='utf8').write(page(n['title'], b, ''))
print('built', len(d['projects']) + 1, 'pages')
