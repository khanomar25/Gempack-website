const {chromium}=require('playwright'),fs=require('fs');(async()=>{
const I=require('path').resolve(__dirname,'logos')+'/';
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
const hd=(w,h)=>{seed=11;let o=`<rect width="${w}" height="${h}" fill="#0C2A21"/>`;const pal=[['#1E5B43','#0F3A2B','#5FA583'],['#2E7D5B','#154A36','#A9D4BC'],['#6FAE8D','#2C7455','#DDF0E5'],['#A9C77A','#5B8443','#E9F2CF'],['#C9B26A','#7E6B2E','#F5EBC5']];
 for(let i=0;i<230;i++){const p=pal[Math.min(4,Math.floor(R(1)*R(1)*0+ (i/230)*2.6+R(2.4)))];o+=leaf(R(w+100,-100),R(h+100,-100),R(420,170)*(w/2048),R(360),...p)}
 const f=[['#D9593A','#EE8A5B'],['#E9A23F','#F5C878'],['#C8436A','#E88AA0'],['#F0E4D2','#FFFFFF']];for(let i=0;i<13;i++){const c=f[i%4];o+=flower(R(w),R(h),R(200,95)*(w/2048),c[0],c[1])}return o};

const GOLD='#D9B777';
// art-deco sunburst for perfume, line botanicals for cream, painted pizza
const deco=(w,h,c,sw)=>{let o='';for(let k=0;k<33;k++){const a=(-90+k*180/32-90)*Math.PI/180;o+=`<path d="M${w/2} ${h*.74}L${w/2+Math.cos(a)*w*1.6} ${h*.74+Math.sin(a)*w*1.6}" stroke="${c}" stroke-width="${sw}"/>`}for(const r of [.14,.2,.42,.46,.78,.82])o+=`<circle cx="${w/2}" cy="${h*.74}" r="${w*r}" fill="none" stroke="${c}" stroke-width="${sw*1.4}"/>`;return o};
const sprig=(x,y,l,a,c,sw)=>{let o=`<g transform="translate(${x} ${y}) rotate(${a})" fill="none" stroke="${c}" stroke-width="${sw}" stroke-linecap="round"><path d="M0 0Q${l*.5} ${-l*.08} ${l} 0"/>`;for(let i=1;i<10;i++){const t=i/10*l,q=l*.2*(1-i/14);for(const s of[-1,1])o+=`<path d="M${t} ${-l*.03}q${q*.5} ${s*q*.75} ${q*1.25} ${s*q*.75}q${-q*.35} ${-s*q*.72} ${-q*1.25} ${-s*q*.75}"/>`}return o+'</g>'};
const sprigs=(w,h,c,sw)=>{let o='';seed=23;for(let j=0;j<7;j++)for(let i=0;i<4;i++)o+=sprig(i*w/3.2+(j%2?w*.12:-w*.05),j*h/6+R(40),w*.3,-60+R(60,-25),c,sw);return o};
const pizzaArt=(cx,cy,r)=>{seed=5;let o=`<circle cx="${cx}" cy="${cy}" r="${r}" fill="#C98645"/><circle cx="${cx}" cy="${cy}" r="${r*.985}" fill="none" stroke="#8E5324" stroke-width="${r*.02}" stroke-dasharray="${r*.09} ${r*.05}" opacity=".5"/><circle cx="${cx}" cy="${cy}" r="${r*.89}" fill="#B8391F"/><circle cx="${cx}" cy="${cy}" r="${r*.86}" fill="#F0B64F"/>`;
 for(let i=0;i<220;i++){const a=R(6.283),d=Math.sqrt(R(1))*r*.8;o+=`<ellipse cx="${cx+Math.cos(a)*d}" cy="${cy+Math.sin(a)*d}" rx="${R(r*.06,r*.015)}" ry="${R(r*.035,r*.01)}" transform="rotate(${R(180)} ${cx+Math.cos(a)*d} ${cy+Math.sin(a)*d})" fill="${['#F8D98C','#E3942F','#FBEBC0','#D9762B'][i%4]}" opacity=".65"/>`}
 for(const [n,d]of[[6,.62],[3,.27]])for(let i=0;i<n;i++){const a=i/n*6.283+d*3,x=cx+Math.cos(a)*r*d,y=cy+Math.sin(a)*r*d,q=r*.125;o+=`<circle cx="${x}" cy="${y}" r="${q}" fill="#A9281B"/><circle cx="${x-q*.08}" cy="${y-q*.08}" r="${q*.86}" fill="#C53A28"/>`;for(let k=0;k<9;k++)o+=`<circle cx="${x+R(q*.6,-q*.6)}" cy="${y+R(q*.6,-q*.6)}" r="${q*.09}" fill="#EE8E78" opacity=".8"/>`}
 for(let i=0;i<7;i++){const a=i/7*6.283+.35,x=cx+Math.cos(a)*r*.44,y=cy+Math.sin(a)*r*.44;o+=leaf(x,y,r*.24,R(360),'#4E9B52','#1F5C33','#A9D48C')}
 for(let i=0;i<8;i++){const a=i/8*6.283,x1=cx+Math.cos(a)*r*.9,y1=cy+Math.sin(a)*r*.9;o+=`<path d="M${cx} ${cy}L${x1} ${y1}" stroke="#7E2A14" stroke-width="${r*.008}" opacity=".45"/>`}return o};
const frame=(w,h,c)=>[0,1,2].map(i=>`<rect x="${90+i*22}" y="${90+i*22}" width="${w-180-i*44}" height="${h-180-i*44}" fill="none" stroke="${c}" stroke-width="${i==1?9:3}"/>`).join('');
const fan=(x,y,sx,sy,r,c)=>{let o=`<g transform="translate(${x} ${y}) scale(${sx} ${sy})" fill="none" stroke="${c}">`;for(let k=0;k<=9;k++){const a=k*10*Math.PI/180;o+=`<path d="M${Math.cos(a)*r*.22} ${Math.sin(a)*r*.22}L${Math.cos(a)*r} ${Math.sin(a)*r}" stroke-width="5"/>`}for(const q of[.22,.6,.66,1])o+=`<path d="M${r*q} 0A${r*q} ${r*q} 0 0 1 0 ${r*q}" stroke-width="${q==1?10:6}"/>`;return o+'</g>'};
const T={
 'bag_deco':svg(1536,2048,`<rect width="1536" height="2048" fill="#000"/>`+deco(1536,2048,'#fff',5)+`<circle cx="768" cy="1515" r="300" fill="#000"/>`+B(538,1285,460,'','#fff')),
 'bag_sprig':svg(1536,2048,`<rect width="1536" height="2048" fill="#F1D9CE"/>`+sprigs(1536,2048,'#C98E78',5)+`<circle cx="768" cy="980" r="390" fill="#F1D9CE"/>`+B(468,680,600,'','#8E4A35')),
 'bag_kraft':svg(1536,2048,`<rect width="1536" height="2048" fill="#fff"/>`+B(448,560,640,'','#000')+W(500,1290,150,'#000')),
 'bag_hd':svg(1536,2048,hd(1536,2048)+B(418,640,700,'#F6F1E6','#12352A')),
 'wine1':svg(800,2200,`<rect width="800" height="2200" fill="#000"/>`+[0,1].map(i=>`<rect x="${70+i*24}" y="${70+i*24}" width="${660-i*48}" height="${2060-i*48}" fill="none" stroke="#fff" stroke-width="${i?3:8}"/>`).join('')+B(200,820,400,'','#fff')),
 'wine2':svg(800,2200,`<rect width="800" height="2200" fill="#DCEEE4"/>`+fans(800,1150,100,'#8FC4A8',4,'#DCEEE4')+`<rect y="1150" width="800" height="1050" fill="#DCEEE4"/>`+B(200,1330,400,'','#2E7D5B')),
};
const b=await chromium.launch();for(const[n,s]of Object.entries(T)){const[,w,h]=s.match(/width="(\d+)" height="(\d+)"/);const p=await b.newPage({viewport:{width:+w,height:+h}});await p.setContent(`<style>body{margin:0}svg{display:block}</style>`+s);if(n=='badge_mask'||n=='tagk')await p.addStyleTag({content:'svg{filter:blur(5px)}'});await p.screenshot({path:`${__dirname}/made/${n}.png`});await p.close()}
await b.close()})()
