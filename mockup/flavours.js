{
const $=s=>document.querySelector(s), all=s=>[...document.querySelectorAll(s)];
all('.drip').forEach((s,i)=>{s.setAttribute('viewBox','0 0 2400 130');s.innerHTML=`<path d="${drip(0,2400,0,22,76,58,i*7+5)}"/>`});
all('.band').forEach((b,i)=>b.style.setProperty('--z',19-i));
all('form').forEach(f=>f.onsubmit=e=>{e.preventDefault();f.querySelector('button').textContent='Mockup only'});
$('#theme').onclick=()=>{const e=document.documentElement,d=e.dataset.theme||(matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light');e.dataset.theme=d=='dark'?'light':'dark'};
const pick=k=>{all('.filters button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.k==k));all('.grid>*').forEach(c=>c.hidden=k!='all'&&c.dataset.k!=k)};
all('.filters button').forEach(b=>b.onclick=()=>pick(b.dataset.k));

// Shop counter: glass case with five tubs, cats on the lid
if($('#counter')){
  const T=[['Cats','#ff9db4','#ff7f9e','cats'],['Making','#ffd34e','#f2b92a','making'],['Out and about','#a8dc8c','#86c566','out'],['Projects','#9cc9ff','#74aef2',''],['Everything','#e6c2f0','#cf9fde','all']];
  const tub=([n,c,d,k],i)=>{const x=78+i*212;return `<a href="${k?'#fresh':'#menu'}" data-k="${k}"><path d="M${x} 388c-6-62 22-78 44-76 6-34 44-46 66-28 26-20 62-4 62 26 26 0 40 26 24 78z" fill="${c}"/>
  <path d="M${x+134} 290c22 0 40 8 38 30 26 0 40 20 24 68h-44c18-40 6-74-18-98z" fill="${d}"/><path d="M${x+28} 350c26-26 60-24 84-6M${x+62} 316c20-16 44-14 62 2" fill="none" stroke="${d}" stroke-width="8" stroke-linecap="round"/>${spr(7,x+22,322,150,42,17,6,i+3)}
  <path d="M${x-8} 382h212l-12 78H${x+4}z" fill="#eef2f6"/><path d="M${x+160} 382h44l-12 78h-32z" fill="#c4ccd6"/><rect x="${x-12}" y="376" width="220" height="14" rx="7" fill="#fff"/>
  <g class="fl"><rect x="${x+4}" y="404" width="188" height="42" rx="9" fill="${c}"/><text x="${x+98}" y="433" ${n.length>11?'style="font-size:21px"':''}>${n}</text></g></a>`};
  $('#counter').innerHTML=`<g transform="translate(60 10)">${cat(monty,{icing:1,tail:0})}</g><g transform="translate(1140 10) scale(-1 1)">${cat(lilliput,{tail:0})}</g>
  <rect x="30" y="222" width="1140" height="250" fill="#fff" opacity=".45"/>${T.map(tub).join('')}
  <path d="M120 236h90L90 460H40V380zM250 236h34L164 460h-34z" fill="#fff" opacity=".35" pointer-events="none"/>
  <rect x="14" y="212" width="1172" height="24" rx="12" fill="#fff"/><path d="M900 212h274a12 12 0 0 1 0 24H900z" fill="#d9c3cc"/>
  <rect x="14" y="460" width="1172" height="110" fill="#ff7f9e"/><rect x="14" y="460" width="1172" height="16" fill="#fff"/>${Array.from({length:9},(_,i)=>`<rect x="${50+i*124}" y="496" width="106" height="90" rx="12" fill="#ff9db4"/>`).join('')}`;
  all('#counter a').forEach(a=>a.addEventListener('click',()=>a.dataset.k&&pick(a.dataset.k)));
}

// Cone with two cat-faced scoops
if($('#cone2')){
  const scoop=(y,c,rim,seed)=>`<path d="M148 ${y-98}l-8-104 92 56zM372 ${y-98}l8-104-92 56z" fill="${c.head}" stroke="${c.head}" stroke-width="14" stroke-linejoin="round"/><path d="M160 ${y-122}l-4-50 44 28zM360 ${y-122}l4-50-44 28z" fill="#e9a3a0"/>
  <circle cx="260" cy="${y}" r="150" fill="${c.head}"/><path d="M330 ${y-133}a150 150 0 0 1 0 266c50-70 60-180 0-266z" fill="${c.shade}"/>
  <path d="${drip(102,418,y+62,y+100,40,40,seed)}" fill="${rim}"/><rect x="92" y="${y+48}" width="336" height="46" rx="23" fill="${rim}"/>
  <ellipse cx="260" cy="${y+30}" rx="58" ry="40" fill="${c.muz}"/>
  <circle cx="200" cy="${y-28}" r="28" fill="${c.eye}"/><circle cx="320" cy="${y-28}" r="28" fill="${c.eye}"/><ellipse cx="206" cy="${y-26}" rx="13" ry="21" fill="#1c0a10"/><ellipse cx="326" cy="${y-26}" rx="13" ry="21" fill="#1c0a10"/><circle cx="211" cy="${y-35}" r="6" fill="#fff"/><circle cx="331" cy="${y-35}" r="6" fill="#fff"/>
  <path d="M246 ${y+8}h28l-14 15z" fill="#e07a86" stroke="#e07a86" stroke-width="5" stroke-linejoin="round"/><path d="M260 ${y+24}c-4 17-24 19-32 7M260 ${y+24}c4 17 24 19 32 7" fill="none" stroke="${c.line}" stroke-width="7" stroke-linecap="round"/>
  <path d="M184 ${y+20}l-74-12M184 ${y+36}l-74 9M336 ${y+20}l74-12M336 ${y+36}l74 9" stroke="${c.wh}" stroke-width="5" stroke-linecap="round"/>`;
  $('#cone2').innerHTML=`<defs><pattern id="wf" width="46" height="46" patternUnits="userSpaceOnUse" patternTransform="rotate(38)"><rect width="46" height="46" fill="#e9b36a"/><path d="M0 0H46M0 0V46" stroke="#b97527" stroke-width="10"/></pattern></defs>
  <path d="M124 520h272L276 792q-16 22-32 0z" fill="url(#wf)"/><path d="M330 520h66L276 792q-8 11-16 11z" fill="#8a4f12" opacity=".28"/>
  ${scoop(430,lilliput,'#fffaf4',9)}${scoop(212,monty,'#7d4b38',21)}
  <path d="M262 62c4-30 18-46 44-52" fill="none" stroke="#33a600" stroke-width="7" stroke-linecap="round"/><circle cx="258" cy="66" r="28" fill="#f3223c"/><circle cx="249" cy="57" r="8" fill="#ff9aa8"/>
  ${spr(6,190,92,140,24,24,9,5)}`;
}
if($('#pals'))$('#pals').innerHTML=`<g>${cat(monty)}</g><g transform="translate(980 0) scale(-1 1)">${cat(lilliput)}</g>`;
}
