fs_=require('fs');fs_.mkdirSync(__dirname+'/ready',{recursive:true});
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const R=__dirname+'/logos/';const b=await chromium.launch();
const uri=f=>'data:image/svg+xml;base64,'+fs.readFileSync(R+f).toString('base64');
const font=fs.readFileSync(__dirname+'/fonts/Manrope.ttf').toString('base64');
let p=await b.newPage({viewport:{width:1200,height:630}});
const hero=fs.readFileSync(__dirname+'/box.jpg').toString('base64');
await p.setContent(`<style>@font-face{font-family:M;src:url(data:font/ttf;base64,${font});font-weight:200 800}body{margin:0;width:1200px;height:630px;position:relative;background:url(data:image/jpeg;base64,${hero}) right center/cover;font-family:M;color:#12352A}</style><img src="${uri('logo.svg')}" style="position:absolute;left:56px;top:48px;height:84px"><div style="position:absolute;left:58px;bottom:60px;width:440px;font-size:58px;line-height:1.06;font-weight:300;letter-spacing:-.04em;text-wrap:balance">Export-ready packaging, made in India<div style="font-size:26px;font-weight:400;letter-spacing:0;margin-top:20px;color:#4B5B54">In business since 2002</div></div>`);
await p.waitForTimeout(400);await p.screenshot({path:__dirname+'/ready/share-card.jpg',type:'jpeg',quality:86});
await b.close()})()