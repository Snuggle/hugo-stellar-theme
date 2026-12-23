// Shared drawing helpers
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
const cols=['#4799ff','#f3223c','#33a600','#ffd34e','#640032'];
const spr=(n,x,y,w,h,len,wd,seed)=>{const r=rng(seed);return Array.from({length:n},(_,i)=>{
  const a=r()*Math.PI,cx=x+(i+.2+r()*.6)*w/n,cy=y+r()*h,dx=Math.cos(a)*len/2,dy=Math.sin(a)*len/2;
  return `<path d="M${cx-dx} ${cy-dy}L${cx+dx} ${cy+dy}" stroke="${cols[i%5]}" stroke-width="${wd}" stroke-linecap="round"/>`}).join('')};

const monty={body:'#5f3827',dark:'#43261b',head:'#6e4231',shade:'#573223',muz:'#43261b',eye:'#f0bf45',toe:'#6e4231',wh:'#f6dccb',line:'#1d0d09'};
const lilliput={body:'#e9e3dc',dark:'#cbc2b8',head:'#f7f3ee',shade:'#e0d8cf',muz:'#ffffff',eye:'#a9cc78',toe:'#cbc2b8',wh:'#a59b92',line:'#5a4a44'};
const cat=(c,{hat,icing,tail=1}={})=>`<g stroke-linecap="round" stroke-linejoin="round">
${tail?`<path d="M392 176c62 6 72 54 58 104-6 24-2 44 14 50" fill="none" stroke="${c.dark}" stroke-width="27"/>`:""}
<path d="M214 196c-14-74 24-112 92-112 78 0 118 46 108 112z" fill="${c.body}"/>
<path d="M340 88c56 10 82 52 74 108h-52c14-44 6-80-22-108z" fill="${c.dark}"/>
<path d="M190 60l-6-60 46 30zM298 58l10-60-48 30z" fill="${c.body}"/><path d="M195 40l-3-24 19 14zM293 38l6-24-20 14z" fill="#e9a3a0"/>
<path d="M180 84c0-40 28-62 65-62s65 22 65 62c0 38-30 56-65 56s-65-18-65-56z" fill="${c.head}"/>
<path d="M283 36c18 11 27 28 27 48 0 38-30 56-65 56 40-14 56-48 38-104z" fill="${c.shade}"/>
<ellipse cx="245" cy="110" rx="29" ry="21" fill="${c.muz}"/>
<circle cx="219" cy="80" r="13" fill="${c.eye}"/><circle cx="271" cy="80" r="13" fill="${c.eye}"/><ellipse cx="225" cy="81" rx="6" ry="10" fill="#1c0a10"/><ellipse cx="277" cy="81" rx="6" ry="10" fill="#1c0a10"/>
<path d="M238 98h14l-7 8z" fill="#d86a76"/><path d="M245 107c-2 8-12 9-16 4M245 107c2 8 12 9 16 4" fill="none" stroke="${c.line}" stroke-width="4"/>
<path d="M214 104l-38-6M214 112l-37 5M276 104l38-6M276 112l37 5" stroke="${c.wh}" stroke-width="2.5"/>
${icing?`<path d="M256 116c12-4 22 2 20 10s-16 10-23 5-5-12 3-15z" fill="#fff"/><path d="M262 124l7-3" stroke="#f3223c" stroke-width="5"/>`:""}
<ellipse cx="238" cy="190" rx="27" ry="15" fill="${c.muz}"/><ellipse cx="296" cy="190" rx="27" ry="15" fill="${c.muz}"/><path d="M231 187v10M243 187v10M289 187v10M301 187v10" stroke="${c.toe}" stroke-width="3"/>
${hat?`<g transform="rotate(-7 245 20)"><path d="M196 26C200-20 226-52 284-46c26 4 36 20 34 40-14-14-26-14-34-8 8 14 10 26 10 40z" fill="#d3122c"/><path d="M284-14c8 14 10 26 10 40h-24c4-24 0-44-12-60 12 2 20 10 26 20z" fill="#9d0a20"/><rect x="186" y="16" width="118" height="24" rx="12" fill="#fff"/><circle cx="318" cy="2" r="14" fill="#fff"/></g>`:""}</g>`;
