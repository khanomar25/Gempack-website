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
const hd=(w,h)=>{seed=11;let o=`<rect width="${w}" height="${h}" fill="#0C2A21"/>`;const pal=[['#1E5B43','#0F3A2B','#5FA583'],['#2E7D5B','#154A36','#A9D4BC'],['#6FAE8D','#2C7455','#DDF0E5'],['#A9C77A','#5B8443','#E9F2CF'],['#C9B26A','#7E6B2E','#F5EBC5']];
 for(let i=0;i<230;i++){const p=pal[Math.min(4,Math.floor(R(1)*R(1)*0+ (i/230)*2.6+R(2.4)))];o+=leaf(R(w+100,-100),R(h+100,-100),R(420,170)*(w/2048),R(360),...p)}
 const f=[['#D9593A','#EE8A5B'],['#E9A23F','#F5C878'],['#C8436A','#E88AA0'],['#F0E4D2','#FFFFFF']];for(let i=0;i<13;i++){const c=f[i%4];o+=flower(R(w),R(h),R(200,95)*(w/2048),c[0],c[1])}return o};
const T={
 'fan_mask':svg(2048,2048,`<rect width="2048" height="2048" fill="#000"/>`+fans(2048,2048,170,'#fff',13,'#000')),
 'spotuv_mask':svg(2048,1536,`<rect width="2048" height="1536" fill="#000"/>`+fans(2048,1536,170,'#fff',12,'#000')+`<circle cx="1024" cy="768" r="455" fill="#000"/>`+B(604,348,840,'','#fff')),
 'badge_mask':svg(2048,1536,`<rect width="2048" height="1536" fill="#000"/>`+B(524,268,1000,'','#fff')),
 'hd':svg(2048,1536,hd(2048,1536)+`<circle cx="1024" cy="768" r="352" fill="#fff"/>`+B(684,428,680,'#2E7D5B','#fff')),
 'hd_plain':svg(2048,2048,hd(2048,2048)),
 'lid_white':svg(2048,1536,`<rect width="2048" height="1536" fill="#F7F5EF"/>`+B(674,418,700,'#2E7D5B','#F7F5EF')),
 'lid_green':svg(2048,1536,`<rect width="2048" height="1536" fill="#12352A"/>`+B(674,418,700,'','#E4F3EA')),
 'bag':svg(1536,2048,`<rect width="1536" height="2048" fill="#2E7D5B"/>`+B(368,640,800,'','#F5FAF7')),
 'bag_white':svg(1536,2048,`<rect width="1536" height="2048" fill="#F7F5EF"/>`+B(418,560,700,'#12352A','#F7F5EF')+W(272,1400,250,'#12352A')),
 'cos1':svg(1024,2048,`<rect width="1024" height="2048" fill="#E4F3EA"/>`+`<g opacity=".9">${fans(1024,900,128,'#A9D4BC',7,'#E4F3EA')}</g><rect y="820" width="1024" height="1228" fill="#E4F3EA"/>`+B(322,1010,380,'#2E7D5B','#E4F3EA')+W(135,1540,190,'#12352A')),
 'cos2':svg(1024,2048,`<rect width="1024" height="2048" fill="#12352A"/><rect y="0" width="1024" height="1100" fill="#12352A"/>`+fans(1024,980,128,'#C9A86A',6,'#12352A')+`<rect y="930" width="1024" height="1118" fill="#12352A"/>`+B(322,1060,380,'','#E3C68F')+W(135,1590,190,'#E3C68F')),
 'cos3':svg(1024,2048,`<rect width="1024" height="2048" fill="#EFC9B4"/><circle cx="1024" cy="300" r="560" fill="#E3A98C"/><circle cx="1024" cy="300" r="330" fill="#D68A6A"/>`+B(120,1010,380,'#12352A','#EFC9B4')+W(120,1500,190,'#12352A')),
 'pizza':svg(2048,2048,`<rect width="2048" height="2048" fill="#C99A68"/>`+[...Array(16)].map((_,i)=>`<path transform="rotate(${i*22.5} 1024 1024)" d="M1024 1024 L960 130 A900 900 0 0 1 1088 130z" fill="#12352A" opacity=".92"/>`).join('')+`<circle cx="1024" cy="1024" r="520" fill="#C99A68"/>`+B(584,584,880,'#12352A','#C99A68')),
 'kraft_logo':svg(2048,1536,`<rect width="2048" height="1536" fill="#fff"/>`+B(724,380,600,'#000','#fff')+W(726,1060,150,'#000')),
 'tag1':svg(1024,1792,`<rect width="1024" height="1792" fill="#F7F5EF"/>`+B(232,560,560,'#2E7D5B','#F7F5EF')+W(195,1290,160,'#12352A')),
 'tag2':svg(1024,1792,`<rect width="1024" height="1792" fill="#12352A"/>`+fans(1024,1900,128,'#2E7D5B',7,'#12352A')+`<rect x="90" y="1080" width="844" height="420" fill="#12352A"/>`+W(135,1190,190,'#E4F3EA')),
 'sweet':svg(2048,1536,`<rect width="2048" height="1536" fill="#FBF3E6"/>`+fans(2048,1536,128,'#E3A98C',8,'#FBF3E6')+`<circle cx="1024" cy="768" r="400" fill="#FBF3E6"/>`+B(684,428,680,'#A9502F','#FBF3E6')),
 'tagk':svg(1024,1792,`<rect width="1024" height="1792" fill="#000"/>`+B(182,560,660,'','#fff')),
 'food':svg(2048,1536,`<rect width="2048" height="1536" fill="#C99A68"/><rect y="980" width="2048" height="556" fill="#2E7D5B"/>`+B(744,500,560,'#12352A','#C99A68')),
 'flute':svg(1024,64,`<rect width="1024" height="64" fill="#4a3019"/><path d="M${[...Array(513)].map((_,i)=>(i*2)+' '+(32+23*Math.sin(i*2/1024*Math.PI*2*12)).toFixed(1)).join('L')}" stroke="#D8AE7E" stroke-width="9" fill="none"/><path d="M0 4H1024M0 60H1024" stroke="#D8AE7E" stroke-width="9"/>`),
};
const b=await chromium.launch();for(const[n,s]of Object.entries(T)){const[,w,h]=s.match(/width="(\d+)" height="(\d+)"/);const p=await b.newPage({viewport:{width:+w,height:+h}});await p.setContent(`<style>body{margin:0}svg{display:block}</style>`+s);if(n=='badge_mask'||n=='tagk')await p.addStyleTag({content:'svg{filter:blur(5px)}'});await p.screenshot({path:`${__dirname}/tex/${n}.png`});await p.close()}
const p=await b.newPage({viewport:{width:1300,height:900}});fs.writeFileSync(__dirname+'/sheet.html',Object.keys(T).map(n=>`<img height=210 src="tex/${n}.png">`).join(' '));await p.goto('file://'+__dirname+'/sheet.html');await p.screenshot({path:__dirname+'/sheet.png'});await b.close()})()
