"""Render public GitHub activity for the profile using gh and Pillow."""
import collections
import json
from pathlib import Path
import subprocess
from PIL import Image, ImageDraw, ImageFont
import math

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
# The calendar doubles as the playing field for a small pixel snake.
W, H = 960, 428
base = Image.new("RGB", (W, H), "#04132d")
d = ImageDraw.Draw(base)

def text(x, y, value, size=19, color="#a9dcff", bold=False, anchor="ls"):
    font = ImageFont.truetype("DejaVuSansMono" + ("-Bold" if bold else "") + ".ttf", size)
    d.text((x, y), str(value), font=font, anchor=anchor, fill=color)

text(28, 37, "GITHUB   /   ACTIVITY", 19, "#68dfff", True)
text(930, 37, days[0]["date"] + "  —  " + days[-1]["date"], 18, anchor="rs")
for i,(amount, caption) in enumerate(measures):
    x = 28 + 231*i
    text(x, 94, amount, 36, "white", True)
    text(x, 122, caption)
    if i:
        d.line((x-29, 68, x-29, 122), fill="#23507d")

targets = [(0, 209)]
for i,week in enumerate(weeks):
    for j,day in enumerate(week):
        x = 28 + round(i*904/len(weeks))
        y = 154 + 17*j
        n = day["contributionCount"]
        shade = sum(n >= k for k in (1, 3, 5, 10))
        color = ["#102e53","#145bc2","#008de6","#27c6ff","#71efff"][shade]
        d.rectangle((x,y,x+12,y+12), fill=color)
        if n:
            targets.append((x+6, y+6))
targets.append((W+90,209))

d.line((28, 295, 932, 295), fill="#225282")
text(28, 327, "LANGUAGES   /   BY FILE SIZE", 18, "#68dfff", True)
colors = ["#83f2ff","#3dbbff","#367aff","#889ffa","#bcdcff"]
top = langs.most_common(4)
rest = sum(langs.values()) - sum(v for _, v in top)
if rest:
    top.append(("Other",rest))
pos = 28
for i,(name,size) in enumerate(top):
    pct = size/sum(langs.values())
    end = pos + 904*pct
    d.rectangle((round(pos),344,max(round(pos), round(end)-3),354),fill=colors[i])
    pos = end
    text(28+185*i, 382, name, 18, colors[i])
    text(28+185*i, 410, f'{pct:.1%}', 20, "white", True)

# Interpolate along the populated cells and animate a short glowing trail.
# Use one palette and GIF delta frames so daily refreshes stay small.
palette = base.quantize(colors=220)
tail = ["#ffffff", "#8df7ff", "#67e5ff", "#47d0ff", "#2eaefe", "#3690ed", "#306aca"]
path = []
for (x,y),(a,b) in zip(targets,targets[1:]):
    steps = max(1,round(math.hypot(x-a,y-b)/12))
    for k in range(steps):
        path.append((round(x+(a-x)*k/steps),round(y+(b-y)*k/steps)))
palette.putpalette(palette.getpalette()[:660] + [v for c in tail for v in bytes.fromhex(c[1:])])
frames = []
for i in range(len(path)):
    image = base.copy()
    draw = ImageDraw.Draw(image)
    for n in reversed(range(min(i+1,len(tail)))):
        x,y = path[i-n]
        radius = 7-n//2
        draw.rectangle((x-radius,y-radius,x+radius,y+radius), fill=tail[n])
        if n == 0:
            draw.rectangle((x+2,y-4,x+4,y-2),fill="#031333")
            draw.rectangle((x+2,y+2,x+4,y+4),fill="#031333")
    frames.append(image.quantize(palette=palette,dither=Image.Dither.NONE))
frames = frames[12:] + frames[:12]
frames[0].save("activity.gif",save_all=True,append_images=frames[1:],
               loop=0,duration=70,disposal=1,optimize=False,include_color_table=False)
