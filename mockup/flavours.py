"""Writes parlour.html, scoops.html and lollies.html: python3 flavours.py"""
from datetime import date
j=''.join
C=dict(pink='#ff9db4',green='#a8dc8c',yellow='#ffd34e',blue='#9cc9ff',lilac='#e6c2f0')
# key: photo, date, words, kind, colour, alt
P=dict(
gruffalo=('gruffalo',(2026,12,22),'Today’s tech project: a browser extension that checks my budget and hides the ‘Buy Now’ button if I cannot afford it. The Gruffalo will have to wait!','making','blue','A Gruffalo toy at checkout with a browser extension saying the Christmas and Gifts budget is already over'),
monty=('p02',(2026,12,18),'','cats','pink','Monty resting his chin on a fluffy grey bed'),
pud=('p03',(2026,12,8),'','making','green','A knitted Christmas pudding in front of a tree'),
soup=('p04',(2026,11,19),'Batch made a lot of broccoli-stilton soup!','making','green','A bowl of green soup on a wooden table'),
fire=('p06',(2026,11,5),'','out','yellow','A bonfire at night'),
pumpkin=('p07',(2026,10,31),'','out','lilac','A glowing carved pumpkin beside a skull'),
box=('p08',(2026,5,28),'','cats','yellow','A brown cat sitting in a small cardboard box'),
hike=('p10',(2026,4,6),'Went on a hike along some canals!','out','blue','Evie with a backpack in a green field'),
field=('p09',(2026,4,6),'Went on a hike along some canals!','out','green','A wide green field under clouds'),
bush=('p13',(2026,4,6),'Went on a hike along some canals!','out','pink','Pink blossom growing over a wooden fence'),
plush=('p14',(2026,4,2),'Selfies from stuffed friends','cats','lilac','A soft grey elephant toy, very close up'),
shed=('p15',(2026,3,22),'Sunny shed','making','yellow','A sunlit wooden shed full of tools'),
sun=('p16',(2026,3,9),'Sunlight stretches','cats','lilac','A pale silver cat resting in the sun'),
fu=('p18',(2026,2,20),'Starting off the new year with some beginner’s Chinese calligraphy! This is: 福 (fú) meaning: good fortune','making','pink','The character fú in black ink on red paper'),
wonder=('p19',(2026,2,11),'He is wondering what’s going on!','cats','green','A cat on a stone patio looking up'),
blep=('p20',(2026,2,2),'Blep!','cats','yellow','Monty with the tip of his tongue out'),
mont=('p22',(2026,1,20),'Mont.','cats','blue','Monty looking down from the top of a cupboard'),
dino=('p23',(2026,1,17),'Friend!','out','green','A model dinosaur with a spiky armoured back'),
sip=('p24',(2026,1,17),'Sip sip','out','yellow','Evie sipping a drink through a straw'),
cave=('p26',(2026,1,11),'He is in the cave!','cats','blue','A brown cat tucked inside a fluffy bed'),
ducks=('p29',(2026,1,1),'New year, new ducks!','out','blue','Yellow rubber ducks floating down a stream'),
bird=('p35',(2025,9,11),'Beautiful massive bird. Who is this?','out','lilac','A hooded crow perched on a flower planter'),
crossing=('p41',(2025,9,8),'Cat’s crossing','out','green','A road sign with a yellow cat on it'),
long1=('p43',(2025,8,28),'Two looonnnnggggg cats','cats','pink','A brown Burmese cat stretched out on the carpet'))
PROJ=[((2026,2,2),'Setting up a Talos Linux-based kubernetes cluster'),((2025,3,3),'It works! It works! 3-node cluster is up'),((2025,2,17),'Studying for an amateur radio license'),((2025,1,7),'Let’s Join the IndieWeb Together'),((2025,1,1),'Learning How to Blog'),((2024,12,23),'Server Cabinet Update: How is it Going?')]
newest=lambda ks: sorted(ks,key=lambda k:P[k][1],reverse=True)
def D(d,y=True): x=date(*d); return f'{x.day} {x:%b}'+(f' {x.year}' if y else '')
def img(k,x=''): p=P[k]; return f'<img {x} src="img/{p[0]}.webp" alt="{p[5]}">'
BIO='My name is Evie, but online I go by @snuggle. I work in tech as a site reliability engineer (SRE), always herding computers around with code!'
SOC=j(f'<a rel="me" href="https://snuggle.link/{n.lower()}">{n}</a>' for n in ['Mastodon','Bluesky','Threads','GitHub'])+'<a href="https://snugg.ie/feed.xml">RSS</a>'
FORM='<form><input id="email" type="email" aria-label="Your email address" placeholder="Your email address"><button class="btn">Subscribe</button></form>'
def page(f,title,font,desc,links,body):
    nav=f'<nav class="in"><a class="logo" href="#top"><img src="img/sprinkles.svg" alt="">snugg.ie</a>'+j(f'<a class="lnk" href="#{h}">{t}</a>' for h,t in links)+'<button id="theme">Lights</button></nav>'
    more=j(f'<a href="{u}">{t}</a>' for u,t in [('index.html','Cake'),('parlour.html','Parlour'),('scoops.html','Scoops'),('lollies.html','Lollies')] if u!=f)
    foot=f'<div class="soc">{SOC}</div><div class="more"><span>Design mockup. Posts are real, from snugg.ie. Other versions:</span>{more}</div>'
    open(f,'w').write(f'''<!DOCTYPE html>
<html lang="en-GB" id="top"><head><meta charset="utf-8"><title>{title}</title>
<meta name="claude:search" content="{desc}">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family={font}&family=Quicksand:wght@500;600;700&display=swap">
<link rel="stylesheet" href="flavours.css"></head><body class="{f[:-5]}">
{body.replace('[[NAV]]',nav).replace('[[FOOT]]',foot)}
<script src="draw.js"></script><script src="flavours.js"></script></body></html>
''')

# 1. Parlour
def card(k):
    p=P[k]; return f'<article class="card" style="background:{C[p[4]]}">{img(k)}<p>{p[2]}</p><time>{D(p[1])}</time></article>'
tubs=[('cats','Cats'),('making','Making'),('out','Out and about'),('friends','Projects'),('all','Everything')]
page('parlour.html','Snugg.ie parlour','Shrikhand','Mockup of a personal blog styled as an ice cream parlour: striped awning, a glass counter with tubs for each kind of post and two cats on top, pastel post cards and a menu board of projects.',[('fresh','Fresh'),('menu','Projects'),('find','Find me')],f'''
<header><div class="awning" aria-hidden="true"></div>[[NAV]]
<div class="in hi"><h1>Hey there! Welcome to my blog.</h1><p>{BIO}</p></div>
<div class="in"><svg id="counter" viewBox="0 0 1200 560" role="img" aria-label="A glass ice cream counter with five tubs. Monty, a brown cat, and Lilliput, a silver cat, sit on top."></svg></div></header>
<main><section class="in sec" id="fresh"><h2>Fresh today</h2>
<div class="fresh"><div class="lead" style="background:{C['blue']}">{img('gruffalo')}<div><p>{P['gruffalo'][2]}</p><time>{D(P['gruffalo'][1])}</time></div></div>{card('monty')}{card('pud')}</div>
<div class="filters" role="group" aria-label="Choose a flavour"><button data-k="all" aria-pressed="true">Everything</button><button data-k="cats">Cats</button><button data-k="making">Making</button><button data-k="out">Out and about</button></div>
<div class="grid">{j(card(k).replace('class="card"',f'class="card" data-k="{P[k][3]}"') for k in newest(['box','soup','hike','sun','pumpkin','plush','ducks','fu','blep','crossing','shed','mont']))}</div></section>
<section class="menu" id="menu"><div class="in"><h2>Today’s projects</h2><ul>{j(f'<li><a href="https://snugg.ie/projects/">{t}</a><i></i><time>{D(d)}</time></li>' for d,t in PROJ)}</ul></div></section></main>
<footer id="find"><div class="in"><div><h2>You’ve reached the bottom!</h2><p>Here’s where you can find me around on the internet, or subscribe to my newsletter.</p>{FORM}</div>[[FOOT]]</div></footer>''')

# 2. Scoops
def band(c,inner,id=''): return f'<section class="band" {id and f"id={id}"} style="--c:{C[c]}"><div class="in">{inner}</div><div class="melt"><svg class="drip" aria-hidden="true"></svg></div></section>'
def one(k,c,cls='',id=''):
    p=P[k]; return band(c,f'<div class="one {cls}">{img(k)}<div><h2>{p[2]}</h2><time>{D(p[1])}</time></div></div>',id)
page('scoops.html','Snugg.ie scoops','Baloo+2:wght@700;800','Mockup of a personal blog as one tall ice cream: full-width pastel bands, one per post, melt into each other down to a waffle cone at the bottom. The header shows two cats as scoops in a cone.',[('latest','Latest'),('walk','Photos'),('projects','Projects'),('cone','Find me')],f'''
<header class="band" style="--c:{C['pink']}">[[NAV]]<div class="in top"><div><h1>Hey there! Welcome to my blog.</h1><p>{BIO}</p><a class="btn" href="#latest">Take a lick</a></div>
<svg id="cone2" viewBox="0 0 520 800" role="img" aria-label="An ice cream cone with two cat-faced scoops: Monty in chocolate on top and Lilliput in vanilla below"></svg></div><div class="melt"><svg class="drip" aria-hidden="true"></svg></div></header>
<main>{one('gruffalo','blue','shot','latest')}{one('soup','green','flip')}
{band('yellow',f'<div class="trio">{j(f"<figure>{img(k)}<figcaption>{P[k][2] or D(P[k][1])}</figcaption></figure>" for k in ["blep","mont","cave"])}</div><h2 class="mid">Monty, mostly</h2>')}
{band('lilac',f'<h2>Went on a hike along some canals!</h2><time>{D(P["hike"][1])}</time><div class="walk">{img("hike")}{img("bush")}{img("field")}</div>','walk')}
{one('fu','pink')}{one('ducks','blue','flip')}
{band('green',f'<h2>Projects</h2><ul class="plist">{j(f"<li><a href=https://snugg.ie/projects/>{t}</a><time>{D(d)}</time></li>" for d,t in PROJ)}</ul>','projects')}</main>
<footer id="cone"><div class="in"><h2>You’ve reached the cone!</h2><p>Here’s where you can find me around on the internet, or subscribe to my newsletter.</p>{FORM}[[FOOT]]</div></footer>''')

# 3. Lollies
def lolly(k,i):
    p=P[k]; return f'<article class="lolly{" bite" if i in (2,7) else ""}" data-k="{p[3]}" style="--c:{C[p[4]]}"><div class="ice">{img(k)}<p>{p[2] if len(p[2])<60 else "This is: 福 (fú) meaning: good fortune"}</p></div><div class="stick"><time>{D(p[1])}</time></div></article>'
page('lollies.html','Snugg.ie lollies','Chango','Mockup of a personal blog where every post is an ice lolly: a photo in a pastel lolly shape with its date printed on the wooden stick. Filter buttons pick a flavour, over a frosty blue ground.',[('box','Lollies'),('multi','Projects'),('find','Find me')],f'''
<header>[[NAV]]<div class="in hi"><h1>Hey there! Welcome to my blog.</h1><p>{BIO}</p></div>
<div class="rack">{j(f'<div class="big" style="--c:{C[P[k][4]]}">{img(k)}<b></b></div>' for k in ['bush','sun','monty','wonder','dino'])}</div><div class="rail"></div></header>
<main><section class="in sec" id="box"><article class="lead"><div class="wrap">{img('gruffalo')}</div><div><h2>{P['gruffalo'][2]}</h2><time>{D(P['gruffalo'][1])}</time></div></article>
<div class="filters" role="group" aria-label="Choose a flavour"><button data-k="all" aria-pressed="true">Everything</button><button data-k="cats">Cats</button><button data-k="making">Making</button><button data-k="out">Out and about</button></div>
<div class="grid">{j(lolly(k,i) for i,k in enumerate(newest(['soup','box','hike','plush','ducks','blep','fu','sip','cave','shed','bird','long1'])))}</div></section>
<section class="multi in" id="multi"><div class="pack"><div><h2>Project multipack</h2><p>Contains 6. Best before the next idea.</p><svg id="pals" viewBox="150 -20 700 250" aria-hidden="true"></svg></div><ul>{j(f'<li><a href="https://snugg.ie/projects/">{t}</a><time>{D(d)}</time></li>' for d,t in PROJ)}</ul></div></section></main>
<footer id="find"><div class="in"><h2>You’ve reached the bottom!</h2><p>Here’s where you can find me around on the internet, or subscribe to my newsletter.</p>{FORM}[[FOOT]]</div></footer>''')
