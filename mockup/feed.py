"""Writes feed.html, the post feed mockup: python3 feed.py"""
import json
from flavours import page,C,D,FORM,j
S=json.load(open('feed.json')); I=json.load(open('icons.json'))
icon=lambda n:f'<svg viewBox="{I[n][0]}" aria-hidden="true"><path fill="currentColor" d="{I[n][1]}"/></svg>'
def meta(slug,url=None):
    y,m,d=map(int,slug.split('/')[:3]); s=S.get(slug,{})
    ic=j(f'<a href="{s[n]}" aria-label="View on {n.title()}">{icon(n)}</a>' for n in I if s.get(n))
    return f'<div class="meta"><a class="d" href="https://snugg.ie/{slug}"><time datetime="{y}-{m:02}-{d:02}">{D((y,m,d))}</time></a>{ic and f"<span>{ic}</span>"}</div>'
def im(n,alt,pos=''): return f'<img src="img/{n}.webp" alt="{alt}"{pos and f" style=object-position:{pos}"}>'
def post(kind,w,c,slug,inner,k): return f'<article class="post {kind}" data-k="{k}" style="--w:{w};--c:{C.get(c,c)}">{inner}{meta(slug)}</article>'
bare=lambda w,c,slug,n,alt,k,pos='': post('bare',w,c,slug,im(n,alt,pos),k)
photo=lambda w,c,slug,n,alt,t,k,pos='': post('photo',w,c,slug,im(n,alt,pos)+f'<p>{t}</p>',k)
def video(w,c,slug,t,k): return post('video',w,c,slug,f'<a class="play" href="{S[slug]["video"]}" aria-label="Play {t}"><svg viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="48" fill="#fff"/><path d="M40 29v42l34-21z" fill="#3b0520" stroke="#3b0520" stroke-width="6" stroke-linejoin="round"/></svg></a><h2>{t}</h2>',k)
F=[
post('feature',12,'blue','2026/12/22/154529/',im('gruffalo','A Gruffalo toy at checkout, with a browser extension saying the Christmas and Gifts budget is already over')+'<p>Today’s tech project: a browser extension that checks my budget and hides the ‘Buy Now’ button if I cannot afford it. The Gruffalo will have to wait!</p>','making'),
bare(4,'pink','2026/12/18/200143/','p02','Monty resting his chin on a fluffy grey bed','cats'),
bare(4,'green','2026/12/08/180500/','p03','A knitted Christmas pudding in front of a tree','making'),
photo(4,'yellow','2026/11/19/batch-made-a-lot-of/','p04','A bowl of green soup on a wooden table','Batch made a lot of broccoli-stilton soup!','making'),
bare(3,'lilac','2026/11/18/174241/','p05','A brown cat peeking over the side of a fleecy bed','cats'),
bare(3,'yellow','2026/11/05/204900/','p06','A bonfire at night','out'),
bare(3,'pink','2026/10/31/194414/','p07','A glowing carved pumpkin beside a skull','out'),
bare(3,'blue','2026/05/28/120343/','p08','A brown cat sitting in a small cardboard box','cats'),
post('album',12,'green','2026/04/06/went-on-a-hike-along/',f'<div class="pics">{im("p10","Evie with a backpack in a green field","50% 35%")}{im("p13","Pink blossom growing over a wooden fence")}{im("p08592","A canal with boats, partly shaded by a bridge")}{im("p08712","A small boat entrance built into a brick canal wall")}<a href="https://snugg.ie/2026/04/06/went-on-a-hike-along/">{im("p08575","White blossom on a branch")}<b>+10 more</b></a></div><p>Went on a hike along some canals! <small>Photos styled by Charlotte</small></p>','out'),
photo(4,'lilac','2026/04/02/selfies-from-stuffed-friends/','p14','A soft grey elephant toy, very close up','Selfies from stuffed friends','cats','50% 80%'),
video(4,'yellow','2026/03/28/i-dont-drink-water/','I don’t drink water','making'),
video(4,'pink','2026/03/23/my-coffee-grinder-broke/','My coffee grinder broke','making'),
photo(4,'blue','2026/03/22/sunny-shed/','p15','A sunlit wooden shed full of tools','Sunny shed','making'),
video(4,'green','2026/03/22/pond-surprise-save-the-frogs/','Pond surprise - save the frogs!','out'),
video(4,'lilac','2026/03/18/lilliput-on-friday-morning/','Lilliput on Friday Morning','cats'),
photo(5,'yellow','2026/03/09/sunlight-stretches/','p16','A pale silver cat resting in the sun','Sunlight stretches','cats','35% 50%'),
post('photo banner',7,'pink','2026/02/20/this-one-isnt-in-a/',im('p17','Chinese characters in black ink on a long strip of red paper')+'<p>This one isn’t in a calligraphic style, I don’t think, but it was my first time writing Chinese characters! This is: 马到成功馬到功成 (mǎdào chénggōng mǎdào chénggōng) meaning: instant success</p>','making'),
photo(4,'green','2026/02/20/starting-off-the-new-year/','p18','The character fú in black ink on red paper','Starting off the new year with some beginner’s Chinese calligraphy! This is: 福 (fú) meaning: good fortune','making'),
photo(4,'blue','2026/02/11/he-is-wondering-whats-going/','p19','A cat on a stone patio looking up','He is wondering what’s going on!','cats','50% 70%'),
photo(4,'lilac','2026/02/02/blep/','p20','Monty with the tip of his tongue out','Blep!','cats','50% 22%'),
post('thought',8,'yellow','2026/02/02/been-playing-around-with-setting/','<p>Been playing around with setting up a Talos Linux-based kubernetes cluster recently, although I’ve found distributed storage very difficult to do cheaply. I need enterprise SSDs with power-loss protection (PLP) for Ceph or it won’t be stable… and then having a HDD network share for bulk storage…</p>','making'),
photo(4,'pink','2026/01/27/180000/','p21','Monty asleep with his chin on a white blanket','Perfection.','cats','50% 55%'),
]
LONG=f'<article class="post feature long" style="--w:12;--c:{C["lilac"]}">{im("server-cabinet-filled","The old wooden server cabinet with servers inside")}<div><h2>Server Cabinet Update: How is it Going?</h2><p>It has been a long time since I’ve given an update on how the server cabinet is going. Well, snugg.ie has had a bit of an upgrade!</p><a class="btn" href="post.html">Read it</a></div>{meta("2024/12/23/server-cabinet-update-how-is/")}</article>'
page('feed.html','Snugg.ie post feed','Shrikhand','Mockup of a blog post feed in ice cream pastels. Photos, captioned photos, videos, albums, short thoughts and long posts each get their own card shape, newest first, with crosspost icons on every card.',[('feed','Posts'),('long','Long posts'),('find','Find me')],f'''
<header><div class="awning" aria-hidden="true"></div>[[NAV]]<div class="in bar"><h1>Posts</h1><div class="filters" role="group" aria-label="Choose a flavour"><button data-k="all" aria-pressed="true">Everything</button><button data-k="cats">Cats</button><button data-k="making">Making</button><button data-k="out">Out and about</button></div></div></header>
<main class="in"><div class="grid" id="feed">{j(F)}</div>
<section id="long"><h2 class="skip">Further back, a long post</h2>{LONG}</section></main>
<footer id="find"><div class="in"><h2>You’ve reached the bottom!</h2><p>Here’s where you can find me around on the internet, or subscribe to my newsletter.</p>{FORM}[[FOOT]]</div></footer>''')
