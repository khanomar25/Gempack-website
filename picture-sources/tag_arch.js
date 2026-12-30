const {chromium}=require('playwright'),fs=require('fs');(async()=>{
const I=require('path').resolve(__dirname,'../assets/images')+'/';
const badge=fs.readFileSync(I+'logo-badge.svg','utf8');
const path=badge.match(/<path[^>]*\/>/)[0], d=path.match(/ d="([^"]+)"/)[1];
const logo=fs.readFileSync(I+'logo.svg','utf8'); const word=logo.match(/<path fill="#12352A" d="([^"]+)"/)[1];
// badge drawn in 0..400 units: disc colour a, artwork colour b
const B=(x,y,s,a,b)=>`<g transform="translate(${x} ${y}) scale(${s/400})">${a?`<circle cx="200" cy="200" r="200" fill="${a}"/>`:''}<path fill="${b}" fill-rule="evenodd" transform="scale(.25)" d="${d}"/></g>`;
const W=(x,y,h,c)=>`<g transform="translate(${x} ${y}) scale(${h/30}) translate(-66 -8)"><path fill="${c}" d="${word}"/></g>`;
const svg=(w,h,b)=>`<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}">${b}</svg>`;
// fan pattern: overlapping arcs
const fans=(w,h,r,c,sw,bg)=>{let o='';const dy=r/2;for(let j=0;j*dy<h+2*r;j++)for(let i=-1;i*2*r<w+2*r;i++){const x=i*2*r+(j%2?r:0),y=j*dy;for(const k of [1,.78,.56,.34,.14])o+=`<circle cx="${x}" cy="${y}" r="${r*k}" fill="${bg}" stroke="${c}" stroke-width="${sw}"/>`}return o};
let seed=7;const R=(a=1,b=0)=>{seed=(seed*16807)%2147483647;return b+(a-b)*(seed/2147483647)};
const leaf=(x,y,l,a,c1,c2,v)=>{const w=l*.3;let veins='';for(let t=.12;t<.92;t+=.05){const hw=w*Math.sin(Math.PI*Math.pow(t,.8))*.86;veins+=`M${l*t} 0L${l*(t+.09)} ${-hw}M${l*t} 0L${l*(t+.09)} ${hw}`}const id='g'+Math.round(R(1e9));return `<g transform="translate(${x} ${y}) rotate(${a})"><defs><linearGradient id="${id}" x1="0" x2="1" y1="0" y2="1"><stop stop-color="${c1}"/><stop offset="1" stop-color="${c2}"/></linearGradient></defs><path d="M0 0C${l*.25} ${-w*1.25} ${l*.7} ${-w*1.1} ${l} 0C${l*.7} ${w*1.1} ${l*.25} ${w*1.25} 0 0z" fill="url(#${id})"/><path d="M0 0L${l} 0${veins}" stroke="${v}" stroke-width="${l*.0055+.8}" fill="none" opacity=".75"/></g>`};
const flower=(x,y,r,c1,c2)=>{let o='';for(let k=0;k<3;k++)for(let i=0;i<9;i++){const rr=r*(1-k*.27);o+=`<g transform="translate(${x} ${y}) rotate(${i*40+k*19})"><path d="M0 0C${rr*.3} ${-rr*.34} ${rr*.8} ${-rr*.3} ${rr} 0C${rr*.8} ${rr*.3} ${rr*.3} ${rr*.34} 0 0z" fill="${[c1,c2,'#FBE3C8'][k]}" stroke="#7C2F1C" stroke-opacity=".25" stroke-width="1.5"/><path d="M${rr*.1} 0L${rr*.85} 0M${rr*.2} 0L${rr*.7} ${rr*.12}M${rr*.2} 0L${rr*.7} ${-rr*.12}" stroke="#7C2F1C" stroke-opacity=".28" stroke-width="1.4"/></g>`}for(let i=0;i<60;i++){const q=R(6.283),z=R(r*.17);o+=`<circle cx="${x+Math.cos(q)*z}" cy="${y+Math.sin(q)*z}" r="${r*.018}" fill="${i%3?'#E9A93B':'#6B3A17'}"/>`}return o};
const hd=(w,h,bare)=>{seed=11;let o=`<rect width="${w}" height="${h}" fill="#0C2A21"/>`;const pal=[['#1E5B43','#0F3A2B','#5FA583'],['#2E7D5B','#154A36','#A9D4BC'],['#6FAE8D','#2C7455','#DDF0E5'],['#A9C77A','#5B8443','#E9F2CF'],['#C9B26A','#7E6B2E','#F5EBC5']];
 for(let i=0;i<230;i++){const p=pal[Math.min(4,Math.floor(R(1)*R(1)*0+ (i/230)*2.6+R(2.4)))];o+=leaf(R(w+100,-100),R(h+100,-100),R(420,170)*(w/2048),R(360),...p)}
 const f=[['#D9593A','#EE8A5B'],['#E9A23F','#F5C878'],['#C8436A','#E88AA0'],['#F0E4D2','#FFFFFF']];for(let i=0;i<(bare?0:13);i++){const c=f[i%4];o+=flower(R(w),R(h),R(200,95)*(w/2048),c[0],c[1])}return o};
const arch=()=>{const W0=1224,H0=1920;let base=hd(W0,H0,true);
 seed=5;const F=[[196,560,104,'#C2376B','#EB86A6'],[1010,470,118,'#E9A93B','#F6CF7E'],[1040,1500,150,'#D8522B','#F08A5D'],[214,1452,132,'#EFE3D3','#FFFFFF'],[640,1640,112,'#C2376B','#EB86A6'],[372,1722,74,'#E9A93B','#F6CF7E']];
 return svg(W0,H0,base+F.map(f=>flower(...f)).join('')+`<circle cx="612" cy="1000" r="392" fill="#fff"/>`+B(612-380,1000-380,760,'#2E7D5B','#fff'))};
const T={hd_arch:arch()};
const b=await chromium.launch();for(const[n,s]of Object.entries(T)){const[,w,h]=s.match(/width="(\d+)" height="(\d+)"/);const p=await b.newPage({viewport:{width:+w,height:+h}});await p.setContent('<style>body{margin:0}svg{display:block}</style>'+s);await p.screenshot({path:`${__dirname}/tex/${n}.png`});}await b.close()})()