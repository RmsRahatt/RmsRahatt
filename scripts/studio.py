"""Generate the vector previews, command-line demo, links and README. Run from repo root."""
from pathlib import Path
from html import escape as esc
import json, math, re
out=Path('motion')
web='https://rmsrahat.me/'
gh='https://github.com/RmsRahatt/'
course=gh+'Advance-Webtech-Task/tree/main/'
# Each demo uses illustrative sample data, not a live service request.
data=[
('notice','AIUB Notice Bot','Node.js · Telegram · React','Checks the AIUB notice board and delivers new posts to a Telegram channel.',web+'aiub-notice-bot.html','Fetch new notices','Format announcement','Message delivered'),
('books','Rahat’s BookStore','PHP · MySQL','Browse the catalogue, add books to a cart and revisit past purchases.',web+'rahats-bookstore.html','Load catalogue','Add one book','Cart updated'),
('parking','Automated Car Parking','Arduino · C++ · RFID','An RFID card opens the gate. Sensors track how many spaces are free.',web+'car-parking.html','Read RFID tag','Check available spaces','Gate open'),
('rent','HomeFinder','Figma · UI design','Filter homes by area and budget, then send a booking request in the prototype.',web+'home-finder.html','Filter by location','Select a home','Request sent'),
('bubbles','Bubble Shooter','C++ · OpenGL','Aim a shot, match three bubbles and watch the collision clear the cluster.',web+'bubble-shooter.html','Calculate trajectory','Check collision','Three bubbles cleared'),
('meals','Mess Management','HTML · CSS · MySQL','Turn daily meal counts into a monthly bill for each member.',web+'mess-management.html','Count daily meals','Apply meal rate','Bill calculated'),
('products','Product Dashboard','Next.js · TypeScript','Edit product details and compare client, server and static rendering.',course+'Final%20Lab%20Task%20Next/product-dashboard','Select product','Update price','Changes saved'),
('students','Student Dashboard','React · JavaScript','Add, find and sort student records using React context.',course+'Final%20Lab%20Task/student-dashboard','Load records','Search for Mira','One match found'),
('university','University System API','NestJS · TypeScript','Connect course enrollment to student notifications.',course+'Task%203/university-system-api','POST /enrollment','POST /notification/send','Enrolled and notified'),
('inventory','Product Inventory API','NestJS · TypeScript','Search products by keyword and browse categories.',course+'Task%204/product-inventory-api','GET /products/search','Filter by keyboard','Results returned'),
('faculty','Faculty Management','NestJS · TypeScript','Create a faculty record with a structured request.',course+'Online%20Task/faculty-management-system','Prepare faculty record','POST /faculties/create-faculty','Faculty created'),
('courses','Course Management API','NestJS · TypeScript','Create a course and update its details by ID.',course+'Task%202/Tasks/course-management-api','POST /course','PATCH /course/7','Course updated'),
('labs','Web Technology Labs','PHP · JavaScript','Explore form handling and user management exercises.',gh+'learning-web-technology-spring-2025-2026-sec-d','Validate fields','Update user details','Profile saved'),
('snake','Snake','JavaScript · Canvas','Steer with arrow keys or the on-screen controls. Try to beat your best score.',web+'#snake-game','Read direction','Collect food','Score +1')]
navy='#061b38'; deep='#031126'; white='#f0faff'; soft='#a1c7ee'; ice='#7ceaff'; blue='#237dff'; mint='#5affc4'; gold='#ffde83'
def txt(x,y,t,z=18,c=white,b=500,anchor='start',font='monospace',extra=''):
 return f'<text x="{x}" y="{y}" fill="{c}" font-size="{z}" font-family="{font}" font-weight="{b}" text-anchor="{anchor}" {extra}>{esc(t)}</text>'
def rect(x,y,w,h,c,r=0,more=''):
 return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" {more}/>'
def dot(x,y,r,c):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
def line(d,c,w=2,more=''):return f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linejoin="round" stroke-linecap="round" {more}/>'
def group(body,a=''):return '<g '+a+'>'+body+'</g>'
def anim(key,values,sec=5,keys='',begin=0):
 return f'<animate attributeName="{key}" values="{values}" dur="{sec}s" begin="{begin}s" repeatCount="indefinite" '+(f'keyTimes="{keys}"' if keys else '')+'/>'
def move(body,values,sec=5,keys='',kind='translate',begin=0):
 return group(f'<animateTransform attributeName="transform" type="{kind}" values="{values}" dur="{sec}s" begin="{begin}s" repeatCount="indefinite" '+(f'keyTimes="{keys}"' if keys else '')+'/>'+body)
def show(body,at=.55,end=.94):
 return group(anim('opacity','0;0;1;1;0',5,f'0;{at};{at+.04};{end};1')+body)
def hide(body,at=.55):
 return group(anim('opacity','1;1;0;0;1',5,f'0;{at};{at+.04};.96;1')+body)
def svg(body,w,h,more=''):
 return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w*3}" height="{h*3}" overflow="hidden">
<defs><linearGradient id="bg" x2="1" y2="1"><stop stop-color="#0a315e"/><stop offset="1" stop-color="#04122b"/></linearGradient><linearGradient id="lit"><stop stop-color="#186aff"/><stop offset="1" stop-color="#40e5ff"/></linearGradient>
<pattern id="grid" width="18" height="18" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="#357fcc" opacity=".4"/></pattern></defs>{more}{body}</svg>'''
def put(n,s): (out/(n+'.svg')).write_text(s+'\n')
def stage(w,h):return rect(0,0,w,h,'url(#bg)')+rect(0,0,w,h,'url(#grid)')
def center(x,y,s,z=18,c=white):return txt(x,y,s,z,c,700,'middle')
def pointer(x,y):
 return move('<path d="M0 0l5 23 5 -7 7 9 4 -4 -8 -9 9 -1Z" fill="white" stroke="#0b3d77" stroke-width="1.5"/>',f'368 147;{x} {y};{x} {y};368 147',5,'0;.43;.74;1')
def plane():
 return '<path d="M-30 0L26 -21 15 24 -6 8Z" fill="#cffaff"/><path d="M-6 8L26 -21 0 13 -7 21Z" fill="#289cff"/>'
def ball(x,y,c):
 return dot(x,y,14,c)+dot(x-5,y-6,3,white)
def meter(x,y,w,h=8):
 return rect(x,y,w,h,'#123d70',2)+f'<rect x="{x}" y="{y}" height="{h}" width="{w}" rx="2" fill="url(#lit)">'+anim('width',f'0;{w};{w};0',5,'0;.58;.94;1')+'</rect>'
def preview(k):
 s=stage(400,200)
 if k=='notice':
  s+=rect(24,40,119,111,'#deefff',3)+rect(24,40,119,26,blue)+center(83,59,'AIUB',16)
  for i in range(4):s+=rect(37,80+16*i,[89,63,82,50][i],6,'#5094c8')
  s+=rect(262,15,106,169,'#11528b',10)+rect(267,20,96,159,deep,8)+rect(302,24,26,4,soft,2)
  s+=center(315,54,'Telegram',16,ice)+line('M145 96H261',blue,2,'stroke-dasharray="4 7"')
  s+=hide(move(plane(),'109 107;109 107;189 65;306 103',5,'0;.12;.33;.59'),.54)
  s+=show(move(rect(274,78,82,53,blue,5)+center(315,101,'Notice',16)+center(315,121,'sent ✓',15),'0 16;0 16;0 0;0 0',5,'0;.54;.64;1'))
 elif k=='books':
  for i,c in enumerate([blue,ice,gold]):
   x=34+i*25;y=69-i*8
   s+=rect(x,y,22,138-y,c)+rect(x+3,y+8,16,3,navy)+rect(x+3,127,16,3,navy)
  s+=line('M23 141H154',soft,6)
  s+=move(rect(0,0,40,54,blue)+rect(4,2,33,49,'#dcfaff')+rect(7,9,27,6,blue)+rect(7,20,19,3,blue),'110 84;110 84;174 17;224 14;274 74;274 74;110 84',5,'0;.12;.3;.38;.58;.94;1')
  s+=line('M212 51h18l26 85h86M240 72h117l-18 52h-87',ice,5)
  for x in [267,326]:s+=dot(x,150,9,blue)+dot(x,150,4,white)
  s+=show(dot(345,41,18,mint)+center(345,48,'1',20,navy))
 elif k=='parking':
  s+=rect(0,146,400,42,'#112e52')+line('M0 169H400',soft,3,'stroke-dasharray="19 15"')
  s+=rect(272,19,112,52,deep)+center(328,38,'RFID',15,soft)+hide(center(328,60,'SCAN',19,gold),.36)+show(center(328,60,'OPEN',19,mint),.36)
  car='<path d="M0 30L9 16 24 14 40 0H80L99 16 119 23 122 42H0Z" fill="#31b8ff"/><path d="M32 16L44 4H75L91 16Z" fill="#0b3270"/>'+rect(59,4,4,15,ice)+rect(105,25,15,6,white)
  for x in [26,95]:car+=dot(x,43,12,deep)+dot(x,43,6,soft)
  s+=move(car,'-80 95;76 95;76 95;410 95',5,'0;.3;.57;1')
  s+=rect(213,87,23,66,blue)+move(line('M225 91H143',white,10)+line('M225 91H143',blue,10,'stroke-dasharray="12 12"'),'0 225 91;0 225 91;88 225 91;88 225 91;0 225 91',5,'0;.34;.54;.87;1','rotate')+dot(225,91,8,ice)
 elif k=='rent':
  s+=rect(22,20,204,158,'#bfeaff')+line('M20 108L230 57M78 17L160 182M24 145L226 92M29 20L108 177',white,11)
  for x,y in [(76,87),(166,129),(145,72)]:
   s+=group(dot(0,0,13,blue if x==145 else '#648bbb')+dot(0,0,5,white)+f'<path d="M-9 9L0 23 9 9" fill="{blue if x==145 else "#648bbb"}"/>',f'transform="translate({x} {y})"')
  s+=move(dot(145,72,18,'none')+line('M111 72h17m34 0h17M145 38v16m0 36v16',navy,2),'15 0;0 0;0 0;15 0',5)
  s+=rect(234,20,146,158,deep)+rect(245,30,124,79,'#63bcf5')+rect(269,59,75,50,white)+'<path d="M257 66L305 35 355 66Z" fill="#1569ca"/>'+rect(296,78,18,31,blue)+hide(center(307,149,'Request',19,ice))+show(center(307,149,'Sent ✓',19,mint))+pointer(312,147)
 elif k=='bubbles':
  for j in range(2):
   for i in range(10):
    x=43+34*i+j*17;y=32+31*j
    obj=ball(x,y,[gold,blue,'#886dff'][(i+j)%3])
    if j==1 and i in [3,4]:obj=hide(ball(x,y,ice))
    s+=obj
  s+=line('M218 174L179 88',soft,2,'stroke-dasharray="2 8"')+hide(move(ball(0,0,ice),'218 166;218 166;179 89;179 89',5,'0;.19;.55;1'))
  for i in range(12):
   x=round(math.cos(i*.524)*95);y=round(math.sin(i*.524)*65)
   s+=show(move(dot(179,80,4,ice),f'0 0;0 0;{x} {y}',5,'0;.55;1'),.55,.75)
  s+=show(center(297,144,'+30',30,mint))+line('M182 188H253',blue,8)
 elif k=='meals':
  s+=txt(24,36,'MEAL LOG',19,ice,700)+txt(235,36,'BILL',19,ice,700)
  for i,word in enumerate(['Breakfast','Lunch','Dinner']):
   y=57+39*i
   s+=rect(25,y,20,20,deep,2,'stroke="#3d93f7"')+txt(59,y+16,word,19)+show(line(f'M29 {y+10}l5 5 9 -11',mint,3),.08+i*.18)
  s+=rect(213,48,165,124,deep,4)+center(295,79,'3 × 50',21,soft)+meter(236,95,119)+show(center(295,142,'150 BDT',25,mint))
 elif k=='products':
  s+=txt(24,33,'PRODUCTS',20,ice,700)
  for i,h in enumerate([48,76,57,111,86]):
   x=25+i*34
   s+=f'<rect x="{x}" y="0" width="22" height="{h}" transform="translate(0 173) scale(1 -1)" fill="url(#lit)">'+anim('height',f'{h//2};{h};{h//2}',5,'',-i*.21)+'</rect>'
  s+=rect(216,26,162,151,deep)+center(297,60,'EDIT PRICE',16,soft)+hide(center(297,102,'$ 28',29))+show(center(297,102,'$ 32',29,mint))+rect(245,122,104,35,blue)+center(297,146,'SAVE',18)+pointer(310,144)
 elif k=='students':
  s+=rect(27,20,346,38,'#0a4485',3)+dot(49,36,8,'none')+line('M55 42l7 7M55 42a8 8 0 1 1 .01 -.01',ice,2)
  for i,c in enumerate('Mira'):s+=show(txt(80+13*i,46,c,21),.1+.1*i)
  for i,n in enumerate(['Rafi','Mira','Toni']):
   y=71+i*38
   row=rect(27,y,345,31,deep)+dot(49,y+15,9,[gold,ice,mint][i])+txt(72,y+22,n,19)+txt(237,y+21,'CSE • 0'+str(i+1),16,soft)
   s+=hide(row,.47) if i!=1 else move(row,'0 0;0 0;0 -38;0 -38;0 0',5,'0;.5;.6;.94;1')
  s+=show(center(200,151,'1 student found',21,mint),.58)
 elif k=='snake':
  for i in range(8):
   s+=f'<rect x="-7" y="-7" width="14" height="14" fill="{white if not i else ice if i<4 else blue}"><animateMotion path="M45 55H283V142H95V55H45" dur="5s" begin="{-2+i*.12}s" repeatCount="indefinite"/></rect>'
  s+=hide(dot(283,142,9,gold),.16)+show(center(330,146,'+1',20,mint),.16,.55) + center(180,105,'SNAKE',23,soft)
 else:
  route,field,reply={
   'university':('POST /enrollment','courseId : 07','201   Enrolled'),
   'inventory':('GET /products/search','keyword : keyboard','200   Found'),
   'faculty':('POST /faculties/create-faculty','name : Dr. Noor','201   Created'),
   'courses':('PATCH /course/7','title : Web Tech','200   Updated'),
   'labs':('PHP / Edit profile','name : Rahat','Saved ✓')}[k]
  s+=rect(15,16,370,166,deep)+txt(30,48,route,18,ice,700)+line('M30 62H370','#205183')+txt(30,96,field,17,soft)+meter(30,111,214,4)+show(txt(30,153,reply,21,mint,700))+hide(txt(30,153,'Sending ...',19,blue))
  if k=='inventory':
   for j in range(3):
    row=rect(273,80+j*27,90,23,'#11427c')+rect(278,84+j*27,14,14,[ice,blue,gold][j])+rect(299,89+j*27,51,4,soft)
    s+=hide(row,.46) if j!=1 else move(row,'0 0;0 0;0 -20;0 -20;0 0',5,'0;.5;.62;.92;1')
   s+=show(center(318,146,'1 item',16,mint))
  elif k=='university':
   for j in range(3):
    s+=dot(281,88+j*31,7,blue)+show(dot(281,88+j*31,7,mint),.12+.27*j)+txt(295,94+j*31,['Course','Enroll','Notify'][j],16)
   s+=line('M281 95v16M281 126v16',blue)
  elif k=='courses':
   s+=rect(266,78,102,81,'#134280')+rect(266,78,102,22,blue)+center(317,95,'ID 07',16)+hide(center(317,134,'Web',16))+show(center(317,134,'Web Tech',16,mint))
  else:
   s+=rect(280,76,76,87,'#103a75')+dot(318,100,13,ice)+'<path d="M294 134Q318 92 342 134Z" fill="#6cceff"/>'+meter(292,143,52,4)
   s+=show(dot(348,139,13,mint)+line('M341 138l5 6 9 -11',deep,3))

 return s
for k,*_ in data:put(k,svg(preview(k),400,200))

# On the left, cycle through the developer profile independently of the project list.
profile = [
 ('whoami', 'Md. Rahat Mostakim', 'Software Engineering student', 'AIUB'),
 ('cat focus.md', 'I build web apps and APIs', 'and connect code to hardware.', 'TypeScript / PHP / C++'),
 ('ls frontend/', 'React and Next.js', 'Tailwind CSS and Vite', 'UI design in Figma'),
 ('ls backend/', 'Node.js and NestJS', 'PHP and MySQL', 'REST APIs and Telegram bots'),
 ('cat hardware.md', 'I use Arduino and RFID', 'to control a parking gate.', 'IR sensors count free spaces.'),
 ('cat community.md', 'AIUB Solution', 'Video Editing Co-Lead', 'Appreciation Award'),
 ('cat contact.txt', 'RmsRahatt on GitHub', 'rmsrahat2002@gmail.com', 'rmsrahat.me'),
]

def type_line(word):
 return ''.join(txt(59+i*15,121,ch,24,white,600,extra='opacity="0"').replace('</text>',anim('opacity','0;0;1;1;0',5,f'0;{.02+.016*i:.3f};{.025+.016*i:.3f};.989;1')+'</text>') for i,ch in enumerate(word) if ch!=' ')+move(group(rect(0,101,12,24,ice)+anim('opacity','1;1;0;0;1',.94,'0;.47;.5;.98;1')),';'.join(f'{59+15*j} 0' for j in range(len(word)+1))+f';{59+15*len(word)} 0',5,'0;'+';'.join(f'{.024+j*.016:.3f}' for j in range(len(word)))+';1')
def term():
 s=rect(0,0,1000,356,deep)+rect(0,0,1000,46,'#0c2850')
 for i,c in enumerate([blue,ice,mint]):s+=dot(24+i*22,23,6,c)
 s+=txt(103,30,'~/rahat',18,soft)+txt(964,30,'PORTFOLIO CLI',17,ice,600,'end')
 s+=line('M513 46V318','#25457b',1)+txt(26,82,'rahat@aiub',21,ice,700)+txt(177,82,'on main',19,soft)+txt(26,121,'$',25,mint,700)
 s+=rect(0,318,1000,38,'#08254c')+rect(0,318,136,38,ice)+txt(23,345,'>_  RUN',20,deep,700)+txt(160,344,'RmsRahatt  /  portfolio',18,soft)
 count=len(data)
 for i,(k,name,stack,desc,url,a,b,c) in enumerate(data):
  cmd,*answers=profile[i%len(profile)]
  body=type_line(cmd)
  for j,v in enumerate(answers):
   row=txt(27,166+j*41,'›',24,blue,700)+txt(56,166+j*41,v,22,mint if j==2 else soft,500)
   body+=show(row,[.32,.46,.60][j])
  body+=center(756,87,name,23,white)+group(preview(k),'transform="translate(537 99) scale(1.10 1.01)"')
  body+=txt(968,344,f'{i+1:02} / {count}',19,ice,600,'end')
  phases=['1' if n==i else '0' for n in range(count)]
  control=f'<animate attributeName="opacity" values="{";".join(phases)}" calcMode="discrete" dur="{count*5}s" repeatCount="indefinite"/>'
  s+=group(control+body,f'opacity="{phases[0]}"')
 s+=meter(28,281,454,5)
 return svg(s,1000,356)
put('terminal',term())
# Animated link graphics use native README anchors.
def arrow(x,y,c):
 return move(line(f'M{x} {y}h21m-9 -9l9 9 -9 9',c,3),'0 0;5 0;0 0',1.75)
icons={
'web':dot(0,0,14,'none').replace('/>',' stroke="#86ecff" stroke-width="2"/>')+line('M-14 0H14M0 -14Q-13 0 0 14Q13 0 0 -14',ice),
'mail':line('M-16 -11H16V11H-16ZM-16 -11L0 2 16 -11',ice,2.5),
'in':rect(-14,-14,28,28,blue,2)+center(0,9,'in',22),
'doc':line('M-11 -15H4L12 -7V15H-11ZM4 -15V-6H12M-6 0H6M-6 7H5',ice),
'code':line('M-7 -8L-16 0 -7 8M7 -8L16 0 7 8M3 -13L-3 13',ice,3),
'play':'<path fill="#7ceaff" d="M-9 -13L13 0 -9 13Z"/>',
'cli':line('M-15 -8L-6 0 -15 8M-1 8H14',ice,3),
'loop':line('M-14 -6H10L4 -12M14 6H-10L-4 12',ice,3)}
links=[
 ('site','Portfolio','web',web),('mail','Email','mail','mailto:rmsrahat2002@gmail.com'),('linkedin','LinkedIn','in','https://www.linkedin.com/in/rms-rahat-07ab902b3'),('cv','My CV','doc',web+'assets/resume.pdf'),
 ('repo','Code','code',''),('view','Details','web',''),('game','Play','play',''),('contact','Contact','mail',web+'#contact'),('projects','Projects','code',gh[:-1]+'?tab=repositories'),('try','Terminal','cli','')]
for k,label,icon,url in links:
 s=rect(0,0,233,62,'#082044')+group(icons[icon],'transform="translate(29 31)"')+txt(56,40,label,24,white,600,'start','Arial,sans-serif')+arrow(190,31,ice)
 s+=rect(0,59,233,3,'#144e86')+move(rect(-80,59,80,3,'url(#lit)'),'0 0;320 0',3)
 put('go-'+k,svg(s,233,62))
# Keep the daily schedule readable even when animations are disabled.
put('daily', """<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 16 16">
  <circle cx="8" cy="8" r="7" fill="#26d994" opacity=".22">
    <animate attributeName="r" values="4;7.8;7.8" dur="2.4s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values=".6;0;0" dur="2.4s" repeatCount="indefinite"/>
  </circle>
  <circle cx="8" cy="8" r="4" fill="#34e8a4" stroke="#038560" stroke-width=".7"/>
</svg>""")
for k,sub,label in [('award','AIUB SOLUTION','Appreciation Award'),('service','CERTIFICATE','Community work'),('tourney','CERTIFICATE','eFootball 2025')]:
 s=stage(360,178)+txt(18,31,sub,16,ice,700)+arrow(304,26,ice)
 if k=='award':
  art=line('M-25 -23H-39Q-36 6 -16 4M25 -23H39Q36 6 16 4',gold,5)+'<path d="M-26 -32H26L20 0Q0 28 -20 0Z" fill="#ffce67"/>'+rect(-4,6,8,20,gold)+rect(-22,24,44,6,gold)+center(0,-5,'★',25,navy)
 else:
  art=rect(-42,-30,84,60,white)+rect(-33,-22,66,5,blue)+line('M-32 -6H29M-32 4H5M-32 14H1',blue,3)+dot(25,16,13,gold)+center(25,22,'★',18,deep)
 s+=move(art,'180 81;180 73;180 81',3.4)
 for j in range(4):s+=group(line('M-5 0H5M0 -5V5',ice)+anim('opacity','0;1;0',2,begin=-j*.4),f'transform="translate({99+j*53} {58 if j%2 else 112})"')
 s+=center(180,157,label,23)
 put(k,svg(s,360,178))
# Station markers and animated code glyphs for section headings.
for k,d in [('terminal','M4 8L12 16 4 24M15 24H28'),('code','M10 8L2 16 10 24M22 8L30 16 22 24M19 3L13 29'),('kit','M5 7H27M5 16H27M5 25H27M11 4V10M23 13V19M13 22V28'),('graph','M2 25L10 15 15 19 29 5M20 5H29V13'),('heart','M16 28L3 15Q-1 0 16 8Q33 0 29 15Z'),('mail','M2 6H30V26H2ZM2 6L16 17 30 6')]:
 put('icon-'+k,svg(line(d,'#197dff',3)+line(d,ice,3,'stroke-dasharray="12 60"').replace('/>','>'+anim('stroke-dashoffset','72;0',3)+'</path>'),32,32))
def image(n,alt,w='100%',url=None):
 tag=f'<img width="{w}" alt="{esc(alt)}" src="motion/{n}.svg"/>'
 if url:return f'<a href="{url}">{tag}</a>'
 return tag
def link(k,w='23%',url=None):
 _,label,_,default=next(l for l in links if l[0]==k)
 return image('go-'+k,label,w,url or default)
def menu(names):return '<p align="center">'+' '.join(link(k) for k in names.split())+'</p>'
def still(n,alt,w='100%'):
 # GitHub adds a link around standalone images. These labels are decorative.
 return '<picture>'+image(n,alt,w)+'</picture>'
def heading(k,name):
 # Flat station signs with a moving light along the route.
 marks={
 'intro':'M-15 -6H-3V-18M-3 -18L14 -1 -3 16 -3 4H-15Z',
 'projects':'M-7 -10L-17 0 -7 10M7 -10L17 0 7 10M4 -15L-4 15',
 'tools':'M-14 -10H14M-14 0H14M-14 10H14M-5 -14V-6M9 -4V4M-9 6V14',
 'activity':'M-17 2H-10L-5 -12 3 14 9 -5 12 2H17',
 'community':'M-10 -13H10V-6Q10 7 0 7Q-10 7 -10 -6ZM0 7V14M-8 14H8M-10 -10H-16Q-16 1 -7 1M10 -10H16Q16 1 7 1',
 'contact':'M-16 -11H16V11H-16ZM-16 -11L0 3 16 -11'}
 art=rect(0,0,1000,68,'#082044')+rect(0,0,5,68,ice)+group(line(marks[k],ice,2.6),'transform="translate(41 34)"')
 art+=txt(80,45,name,32,white,700,'start','Arial,sans-serif')
 small=art+line('M514 42H532L549 25H579','#347ab9',2)+dot(579,25,5,ice)
 put('section-'+k+'-small',svg(small,600,68))
 art+=line('M599 42H712L729 25H973','#245d97',2)
 for x,y in [(599,42),(712,42),(729,25),(849,25),(973,25)]:
  art+=dot(x,y,5,'#348cdf')+dot(x,y,2,navy)
 art+='<circle r="4" fill="#86efff"><animateMotion path="M599 42H712L729 25H973" dur="5s" repeatCount="indefinite"/></circle>'
 put('section-'+k,svg(art,1000,68))
 return (f'<picture><source media="(max-width: 600px)" srcset="motion/section-{k}-small.svg"/>'
         +image('section-'+k,name)+'</picture>')
def category(k,name):
 return '## '+still('icon-'+k,'','28')+' &nbsp;'+name
def gallery(ids):
 rows=['<table>']
 for i in ids:
  k,name,tech,desc,url,*_=data[i]
  action='game' if k=='snake' else ('repo' if url.startswith(gh) else 'view')
  links=link(action,'94',url)
  if k=='books':links+=' '+link('repo','86',gh+'online-book-store')
  rows.append(f'''<tr>
<td width="43%">{image(k,name+' animated preview','100%',url)}</td>
<td><h3><a href="{url}">{name}</a></h3><em>{tech}</em><p>{desc}</p>{links}</td>
</tr>''')
 return '\n'.join(rows+['</table>'])
badges=Path('scripts/technologies.md').read_text().strip()
oldbadges=Path('scripts/counters.md').read_text().strip()
readme=f'''{image('metro','Md. Rahat Mostakim • Software Engineering at AIUB • Dhaka metro at dusk','100%',web)}

{menu('site linkedin mail cv')}

{heading('intro','Introduction')}

### Hi, I’m Md. Rahat Mostakim. I study Software Engineering at AIUB.

### I build web apps, write APIs and connect software to hardware. My Notice Bot sends campus updates straight to Telegram.

{category('terminal','Portfolio Terminal')}

{still('terminal','Rahat introduces himself with whoami, then shares his skills and interests alongside 14 animated projects.')}

{still('go-try','Terminal','126')}

{heading('projects','Projects')}

{image('rail','2023 · Smart Parking / 2024 · HomeFinder / 2025 · Notice Bot / 2026 · BookStore','100%',web+'#portfolio')}

{category('code','Campus, Commerce & Hardware')}

Select a preview to explore the project. The animations use sample data.

{gallery([0,1,2,5])}

{category('code','Interfaces & Games')}

{gallery([3,4,6,7,13])}

{category('code','Backend APIs & Web Labs')}

{gallery([8,9,10,11,12])}

{heading('tools','Tools & Technologies')}

{badges}

{heading('activity','GitHub Activity')}

<a href="{gh}RmsRahatt/actions/workflows/activity.yml"><img width="100%" src="https://raw.githubusercontent.com/RmsRahatt/RmsRahatt/insights/activity.svg" alt="GitHub activity, active days, commits and language distribution"/></a>

{still('daily','','16')} <strong>Auto-updated daily</strong> &nbsp;·&nbsp; Language shares reflect file sizes in my original public repositories, excluding this profile.

{heading('community','Community & Recognition')}

I served as **Video Editing Co-Lead at AIUB Solution**. Open an award below to see the original and the story behind it.

<p align="center">{image('award','AIUB Solution Appreciation Award','32%',web+'achievement-trophy.html')} {image('service','Certificate of Appreciation','32%',web+'certificate-appreciation.html')} {image('tourney','eFootball Tournament 2025 certificate','32%',web+'certificate-efootball.html')}</p>

{heading('contact','Get in Touch')}

Have a campus project, a web app or a hardware prototype in mind? Send me a note at **rmsrahat2002@gmail.com**.

{menu('mail linkedin projects contact')}

{image('river','A ferry crossing the river by moonlight','100%',web)}

{oldbadges}
'''
Path('README.md').write_text(readme)

from base64 import b64encode
def embed(k):
 return 'data:image/svg+xml;base64,'+b64encode((out/(k+'.svg')).read_bytes()).decode('ascii')
template=Path('scripts/console.html').read_text()
payload=json.dumps([list(p)+[embed(p[0])] for p in data],ensure_ascii=False)
Path('terminal.html').write_text(template.replace('METRO_IMAGE',embed('metro')).replace('PROJECT_DATA',payload))

import zipfile
with zipfile.ZipFile('terminal.zip','w') as archive:
    info=zipfile.ZipInfo('terminal.html')
    info.compress_type=zipfile.ZIP_DEFLATED
    archive.writestr(info,Path('terminal.html').read_bytes())
