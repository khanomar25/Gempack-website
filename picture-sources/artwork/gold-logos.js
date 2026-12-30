// Sharp versions of the gold foil logo: two swing tag shapes, the drawer box lid (with a thin gold edge) and the magnetic box lid.
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');(async()=>{
const d=fs.readFileSync(path.resolve(__dirname,'logos/logo-badge.svg'),'utf8').match(/<path[^>]*\/>/)[0].match(/ d="([^"]+)"/)[1];
const b=await chromium.launch();
for(const[n,w,h,s,x,y,edge]of[['tagk',2048,3584,1320,364,3584*.4967-660,0],['tagk_arch',2048,3213,1294,377,3213*.4967-647,0],['badgek',4096,3072,2000,1048,536,9],['badge_hd',4096,3072,2000,1048,536,0]]){
 const p=await b.newPage({viewport:{width:w,height:h}});
 await p.setContent(`<style>body{margin:0;background:#000}svg{display:block;filter:blur(3.5px)}i{position:absolute;inset:0;border:${edge}px solid #fff;box-sizing:border-box}</style><svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}"><g transform="translate(${x} ${y}) scale(${s/400})"><path fill="#fff" fill-rule="evenodd" transform="scale(.25)" d="${d}"/></g></svg>${edge?'<i></i>':''}`);
 await p.screenshot({path:path.join(__dirname,'made',n+'.png')})}
await b.close()})()
