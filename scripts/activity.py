"""Render public GitHub activity for the profile using gh and the standard library."""
import collections
import json
from pathlib import Path
import subprocess
from xml.sax.saxutils import escape

query = """
{user(login:"RmsRahatt"){
  contributionsCollection {
    totalCommitContributions
    contributionCalendar {totalContributions weeks {contributionDays {date contributionCount}}}
  }
  repositories(first:100,privacy:PUBLIC,ownerAffiliations:OWNER,isFork:false) {
    nodes { name languages(first:100) {edges {size node {name}}} }
  }
}}
"""
data = json.loads(subprocess.check_output(['gh','api','graphql','-f','query='+query]))['data']['user']
repos = data['repositories']['nodes']
stats = data['contributionsCollection']
calendar = stats['contributionCalendar']
weeks = [w['contributionDays'] for w in calendar['weeks']]
days = [d for w in weeks for d in w]
langs = collections.Counter()
for repo in repos:
    if repo['name'].lower() == 'rmsrahatt':
        continue
    for edge in repo['languages']['edges']:
        langs[edge['node']['name']] += edge['size']
measures = [
    (calendar['totalContributions'],'Contributions'),
    (stats['totalCommitContributions'],'Commits'),
    (sum(d['contributionCount']>0 for d in days),'Active days'),
    (max(d['contributionCount'] for d in days),'Best day'),
]
out = ['''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 574" width="1000" height="574">
<defs><linearGradient id="bg" x2="1" y2="1"><stop stop-color="#0c326a"/><stop offset=".56" stop-color="#061631"/><stop offset="1" stop-color="#092656"/></linearGradient></defs>
<style>text{font-family:Arial,sans-serif}.m{font-family:monospace;letter-spacing:1px}
@media(prefers-reduced-motion:reduce){.snake{display:none}}
@media(prefers-reduced-motion:no-preference){.bars{animation:grow 1.6s ease-out;transform-origin:40px 0}@keyframes grow{from{transform:scaleX(.45)}}}</style>
<rect width="1000" height="574" rx="26" fill="url(#bg)"/>''']
def label(x,y,s,size=22,color='#a5dcff',style=''):
    out.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" {style}>{escape(str(s))}</text>')
label(40,49,'GITHUB  /  ACTIVITY',21,'#86efff','class="m"')
label(960,49,days[0]['date']+'  —  '+days[-1]['date'],20,'#c0e4ff','class="m" text-anchor="end"')
for i,(val,caption) in enumerate(measures):
    x=40+242*i
    label(x,124,val,59,'white','font-weight="bold"')
    label(x,158,caption,24)
    if i:
        out.append(f'<path d="M{x-38} 84v74" stroke="#2c5986"/>')
width=922/len(weeks)
points=[]
for i,week in enumerate(weeks):
    for j,d in enumerate(week):
        x=round(39+i*width,1)
        y=199+17*j
        n=d['contributionCount']
        color=['#183965','#225cc5','#268cff','#3dccff','#99faff'][sum(n>=k for k in (1,3,5,10))]
        out.append(f'<rect x="{x}" y="{y}" width="14" height="14" rx="3" fill="{color}"/>')
        if n:
            points.append((x+7,y+7))
route='M-10 255 '+''.join(f'L{x} {y}' for x,y in points)+'L1020 255'
out.append('<g class="snake">')
for k in range(9,-1,-1):
    out.append(f'<circle r="{8-k*.5}" fill="{"#fff" if not k else "#5feaff"}" opacity="{1-k*.09:.2f}"><animateMotion dur="18s" begin="{-2+k*.11:.2f}s" repeatCount="indefinite" path="{route}"/></circle>')
out.append('</g><path d="M40 355H960" stroke="#33557b"/>')
label(40,405,'LANGUAGES  /  PUBLIC CODE BY SIZE',20,'#86efff','class="m"')
colors=['#83f2ff','#3dbbff','#367aff','#889ffa','#bcdcff']
top=langs.most_common(4)
rest=sum(langs.values())-sum(v for _,v in top)
if rest:
    top.append(('Other',rest))
x=40
for i,(name,amount) in enumerate(top):
    pct=amount/sum(langs.values())
    w=pct*920
    out.append(f'<rect class="bars" x="{x:.2f}" y="432" width="{max(w-3,1):.2f}" height="18" fill="{colors[i]}" rx="4"/>')
    x+=w
    label(40+i*192,495,name,23,colors[i])
    label(40+i*192,537,f'{pct:.1%}',30,'white','font-weight="bold"')
Path('activity.svg').write_text('\n'.join(out)+'</svg>\n')
