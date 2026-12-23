{
const $=s=>document.querySelector(s), all=s=>document.querySelectorAll(s);
all('.drip').forEach((s,i)=>{s.setAttribute('viewBox','0 0 2400 130');s.innerHTML=`<path d="${drip(0,2400,0,22,76,58,i*7+5)}"/>`});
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
if($('#cake'))$('#cake').innerHTML=`<defs><mask id="bite"><rect x="0" y="-80" width="640" height="800" fill="#fff"/><g fill="#000"><circle cx="104" cy="336" r="40"/><circle cx="122" cy="380" r="34"/><circle cx="110" cy="424" r="32"/></g></mask><mask id="gone"><rect x="0" y="-80" width="640" height="800" fill="#fff"/><g transform="translate(-17 0)" fill="#000"><circle cx="104" cy="336" r="40"/><circle cx="122" cy="380" r="34"/><circle cx="110" cy="424" r="32"/></g></mask><clipPath id="in"><rect x="108" y="338" width="90" height="118"/></clipPath></defs>
<path d="M270 604h100l24 40H246z" fill="#cfe4ff"/><path d="M340 604h30l24 40h-40z" fill="#8fb4e6"/><rect x="10" y="588" width="620" height="24" rx="12" fill="#eaf3ff"/><path d="M420 588h198a12 12 0 0 1 0 24H420z" fill="#a9c8f2"/>
${tier(42,456,556,132,11)}
<g clip-path="url(#in)" mask="url(#gone)"><g fill="#e8b35f"><circle cx="128" cy="352" r="35"/><circle cx="138" cy="396" r="32"/><circle cx="122" cy="430" r="30"/></g><path d="M112 372h52" stroke="#fff4f0" stroke-width="9"/><path d="M112 410h56" stroke="#e23c5c" stroke-width="8"/></g>
<g mask="url(#bite)">${tier(108,324,424,132,23)}</g>
<g fill="#e8b35f"><circle cx="64" cy="436" r="8"/><circle cx="84" cy="426" r="5"/><circle cx="46" cy="440" r="5"/><circle cx="22" cy="580" r="7"/></g>
${tier(172,192,296,132,37)}${cat(monty,{hat:1,icing:1})}`;

// Culprit portrait for the incident log
if($('#mug'))$('#mug').innerHTML=cat(monty);

all('.ph img').forEach(i=>{i.onerror=()=>i.remove();if(i.complete&&!i.naturalWidth)i.remove()});
$('#theme').onclick=()=>{const e=document.documentElement,d=e.dataset.theme||(matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light');e.dataset.theme=d=='dark'?'light':'dark'};
all('form').forEach(f=>f.onsubmit=e=>{e.preventDefault();f.querySelector('button').textContent='Mockup only'});
}
