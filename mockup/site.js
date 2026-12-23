{
const $=s=>document.querySelector(s), all=s=>document.querySelectorAll(s);
// Repeatable pseudo-random numbers, so the icing looks the same on every load
const rng=n=>()=>((n=Math.imul(n^n>>>15,2246822519)+0x9e3779b9|0)>>>0)/2**32;
// Icing: a flat top edge with round-ended fingers of varying length
const drip=(x0,x1,top,base,max,w,seed)=>{
  const r=rng(seed), n=Math.round((x1-x0+w*.6)/(w*1.6)), f=(x1-x0)/(n+(n-1)*.6), g=f*.6;
  let d=`M${x0} ${top}H${x1}`;
  for(let i=0;i<n;i++){
    d+=`V${base+r()*max}a${f/2} ${f/2} 0 0 1 ${-f} 0V${base}`;
    if(i<n-1)d+=`a${g/2} ${g/2} 0 0 0 ${-g} 0`;
  }
  return d+'Z';
};
all('.drip').forEach((s,i)=>{s.setAttribute('viewBox','0 0 2400 130');s.innerHTML=`<path d="${drip(0,2400,0,22,76,58,i*7+5)}"/>`});
const cols=['#4799ff','#f3223c','#33a600','#ffd34e','#640032'];
const spr=(n,x,y,w,h,len,wd,seed)=>{const r=rng(seed);return Array.from({length:n},(_,i)=>{
  const a=r()*Math.PI,cx=x+(i+.2+r()*.6)*w/n,cy=y+r()*h,dx=Math.cos(a)*len/2,dy=Math.sin(a)*len/2;
  return `<path d="M${cx-dx} ${cy-dy}L${cx+dx} ${cy+dy}" stroke="${cols[i%5]}" stroke-width="${wd}" stroke-linecap="round"/>`}).join('')};

// One cake tier = one server in the cluster
const tier=(x,y,w,h,seed)=>{
  const n=Math.floor((w-120)/62), bw=(w-120)/n;
  const bays=Array.from({length:n},(_,i)=>`<rect x="${x+24+i*bw}" y="${y+58}" width="${bw-8}" height="${h-76}" rx="5" fill="#2b0b14"/><rect x="${x+24+i*bw+7}" y="${y+h-32}" width="${bw-22}" height="5" rx="2" fill="#7d4339"/>`).join('');
  const led=['','b','c'].map((c,i)=>`<circle class="blink ${c}" cx="${x+w-74+i*21}" cy="${y+h-32}" r="6" fill="${['#5cf07a','#ffd34e','#5cf07a'][i]}"/>`).join('');
  return `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="12" fill="#5b2620"/><path d="M${x+w-46} ${y}h34a12 12 0 0 1 12 12v${h-24}a12 12 0 0 1-12 12h-34z" fill="#3d1418" opacity=".55"/>${bays}${led}
  <path d="${drip(x-9,x+w+9,y+6,y+24,34,34,seed)}" fill="#c98a9c" opacity=".55" transform="translate(5 7)"/>
  <path d="${drip(x-9,x+w+9,y,y+20,34,34,seed)}" fill="#fff4f0"/><rect x="${x-9}" y="${y-13}" width="${w+18}" height="26" rx="13" fill="#fff"/>
  ${spr(Math.round(w/27),x+4,y-4,w-8,20,17,7,seed+3)}`;
};
const cat=`<g stroke-linecap="round" stroke-linejoin="round">
<path d="M392 176c62 6 72 54 58 104-6 24-2 44 14 50" fill="none" stroke="#70472f" stroke-width="27"/>
<path d="M446 226l24 5M449 258l22 7M446 290l23 2" stroke="#472a1c" stroke-width="8"/>
<path d="M214 196c-14-74 24-112 92-112 78 0 118 46 108 112z" fill="#8f5f40"/>
<path d="M340 88c56 10 82 52 74 108h-52c14-44 6-80-22-108z" fill="#70472f"/>
<path d="M352 98c10 10 14 20 15 32M378 114c8 10 12 20 12 32M398 140c5 8 6 16 6 24" fill="none" stroke="#472a1c" stroke-width="9"/>
<path d="M190 60l-6-60 46 30zM298 58l10-60-48 30z" fill="#8f5f40"/><path d="M195 40l-3-24 19 14zM293 38l6-24-20 14z" fill="#e9a3a0"/>
<path d="M180 84c0-40 28-62 65-62s65 22 65 62c0 38-30 56-65 56s-65-18-65-56z" fill="#9c6a48"/>
<path d="M283 36c18 11 27 28 27 48 0 38-30 56-65 56 40-14 56-48 38-104z" fill="#7d5136"/>
<path d="M245 26v20M226 30l4 15M264 30l-4 15M186 80l19 4M187 98l18-2M304 80l-19 4M303 98l-18-2" stroke="#472a1c" stroke-width="7"/>
<ellipse cx="245" cy="110" rx="29" ry="21" fill="#f0d9c2"/>
<circle cx="219" cy="80" r="13" fill="#ffe27a"/><circle cx="271" cy="80" r="13" fill="#ffe27a"/><ellipse cx="225" cy="81" rx="6" ry="10" fill="#1c0a10"/><ellipse cx="277" cy="81" rx="6" ry="10" fill="#1c0a10"/>
<path d="M238 98h14l-7 8z" fill="#d86a76"/><path d="M245 107c-2 8-12 9-16 4M245 107c2 8 12 9 16 4" fill="none" stroke="#472a1c" stroke-width="4"/>
<path d="M214 104l-38-6M214 112l-37 5M276 104l38-6M276 112l37 5" stroke="#fff4e8" stroke-width="2.5"/>
<path d="M256 116c12-4 22 2 20 10s-16 10-23 5-5-12 3-15z" fill="#fff"/><path d="M262 124l7-3" stroke="#f3223c" stroke-width="5"/>
<ellipse cx="238" cy="190" rx="27" ry="15" fill="#f0d9c2"/><ellipse cx="296" cy="190" rx="27" ry="15" fill="#f0d9c2"/><path d="M231 187v10M243 187v10M289 187v10M301 187v10" stroke="#c9a386" stroke-width="3"/>
<g transform="rotate(-7 245 20)"><path d="M196 26C200-20 226-52 284-46c26 4 36 20 34 40-14-14-26-14-34-8 8 14 10 26 10 40z" fill="#d3122c"/><path d="M284-14c8 14 10 26 10 40h-24c4-24 0-44-12-60 12 2 20 10 26 20z" fill="#9d0a20"/><rect x="186" y="16" width="118" height="24" rx="12" fill="#fff"/><circle cx="318" cy="2" r="14" fill="#fff"/></g></g>`;
if($('#cake'))$('#cake').innerHTML=`<defs><mask id="bite"><rect x="0" y="-80" width="640" height="800" fill="#fff"/><g fill="#000"><circle cx="104" cy="336" r="40"/><circle cx="122" cy="380" r="34"/><circle cx="110" cy="424" r="32"/></g></mask><mask id="gone"><rect x="0" y="-80" width="640" height="800" fill="#fff"/><g transform="translate(-17 0)" fill="#000"><circle cx="104" cy="336" r="40"/><circle cx="122" cy="380" r="34"/><circle cx="110" cy="424" r="32"/></g></mask><clipPath id="in"><rect x="108" y="338" width="90" height="118"/></clipPath></defs>
<path d="M270 604h100l24 40H246z" fill="#cfe4ff"/><path d="M340 604h30l24 40h-40z" fill="#8fb4e6"/><rect x="10" y="588" width="620" height="24" rx="12" fill="#eaf3ff"/><path d="M420 588h198a12 12 0 0 1 0 24H420z" fill="#a9c8f2"/>
${tier(42,456,556,132,11)}
<g clip-path="url(#in)" mask="url(#gone)"><g fill="#e8b35f"><circle cx="128" cy="352" r="35"/><circle cx="138" cy="396" r="32"/><circle cx="122" cy="430" r="30"/></g><path d="M112 372h52" stroke="#fff4f0" stroke-width="9"/><path d="M112 410h56" stroke="#e23c5c" stroke-width="8"/></g>
<g mask="url(#bite)">${tier(108,324,424,132,23)}</g>
<g fill="#e8b35f"><circle cx="64" cy="436" r="8"/><circle cx="84" cy="426" r="5"/><circle cx="46" cy="440" r="5"/><circle cx="22" cy="580" r="7"/></g>
${tier(172,192,296,132,37)}${cat}`;

// Culprit portrait for the incident log
if($('#mug'))$('#mug').innerHTML=cat;

all('.ph img').forEach(i=>{i.onerror=()=>i.remove();if(i.complete&&!i.naturalWidth)i.remove()});
$('#theme').onclick=()=>{const e=document.documentElement,d=e.dataset.theme||(matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light');e.dataset.theme=d=='dark'?'light':'dark'};
all('form').forEach(f=>f.onsubmit=e=>{e.preventDefault();f.querySelector('button').textContent='Mockup only'});
}
