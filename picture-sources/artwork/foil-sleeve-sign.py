# Gold pattern inside the magnetic lid, bottle sleeve, company sign and the export carton's print.
# Each is drawn at the true shape of the panel it is printed on.
import math
import re,sys,json,subprocess,os
HERE=os.path.dirname(os.path.abspath(__file__))+'/';R=HERE+'logos/'
svg=open(R+'logo-badge.svg').read();ring=re.search(r'<path.*',svg,re.S).group(0).rsplit('</svg>',1)[0]
_n=[0]
def badge(cx,cy,r,ink,bg=None,light=False):
    """ink on a light sheet: solid ink ring with the lettering left open. light=True: pale ink on a dark sheet. bg: two colours, whole badge"""
    T=f'translate({cx-r},{cy-r}) scale({r/200})'
    if bg:return f'<g transform="{T}"><circle cx="200" cy="200" r="200" fill="{bg}"/>{ring.replace("#fff",ink)}</g>'
    if light:return f'<g transform="{T}">{ring.replace("#fff",ink)}</g>'
    _n[0]+=1;i=_n[0]
    return f'<mask id="k{i}" maskUnits="userSpaceOnUse" x="0" y="0" width="400" height="400"><circle cx="200" cy="200" r="199" fill="#fff"/>{ring.replace("#fff","#000")}</mask><g transform="{T}"><circle cx="200" cy="200" r="199" fill="{ink}" mask="url(#k{i})"/></g>'
def name(x,y,s,ink,anchor='middle'):return f'<g font-family="Manrope" font-weight="600" font-size="{s}" fill="{ink}" text-anchor="{anchor}" letter-spacing="{-.02*s}"><text x="{x}" y="{y}">Gempack</text><text x="{x}" y="{y+s*1.05}">Enterprises</text></g>'
A={}
def art(n,w,h,body,bg=None):A[n]=f'<svg xmlns="http://www.w3.org/2000/svg" width="{int(w*300)}" height="{int(h*300)}" viewBox="0 0 {w*100} {h*100}">'+(f'<rect width="100%" height="100%" fill="{bg}"/>' if bg else '')+body+'</svg>'
def fan(n,w,h,fg,bg,rad=30,nm=False):
    W,H=w*100,h*100;s='';q=9
    for i,sw in((0,.9),(2.6,.55),(4.6,.55)):s+=f'<rect x="{q+i}" y="{q+i}" width="{W-2*(q+i)}" height="{H-2*(q+i)}" fill="none" stroke="{fg}" stroke-width="{sw}"/>'
    m=q+4.6
    for x,y,a in((m,m,0),(W-m,m,90),(W-m,H-m,180),(m,H-m,270)):
        g=''.join(f'<path d="M0 0L{37*math.cos(math.radians(t))} {37*math.sin(math.radians(t))}"/>' for t in range(9,90,9));s+=f'<g transform="translate({x},{y}) rotate({a})" fill="none" stroke="{fg}" stroke-width=".55">{g}'+''.join(f'<path d="M{r} 0A{r} {r} 0 0 1 0 {r}"/>' for r in(14,24,26,37))+'</g>'
    art(n,w,h,s+badge(W/2,H/2,rad,fg,light=True),bg)
fan('foil_mask',2.5,1.7,'#fff','#000')
W,H=145,154;s=''.join(f'<rect x="{q}" y="{q}" width="{W-2*q}" height="{H-2*q}" fill="none" stroke="#D9B777" stroke-width="{k}"/>' for q,k in((8,.9),(10.6,.5)))
art('sleeve',1.45,1.54,s+badge(W/2,62,27,'#D9B777',light=True)+name(W/2,107,12.5,'#D9B777'),'#15233F')
# sign and carton print
G='#1F5A41'
art('sign',3.6*2,1*2,badge(100,100,86,G)+f'<g font-family="Manrope" font-weight="600" font-size="82" fill="{G}" letter-spacing="-2"><text x="222" y="92">Gempack</text><text x="222" y="172">Enterprises</text></g>')
I='#143A2D'
# carton front, 1.67 x 1.07: logo, name and the three usual handling marks
W,H=167,107
arrow=lambda x:f'<path d="M{x} 78V66M{x-4} 70L{x} 65L{x+4} 70" fill="none" stroke="{I}" stroke-width="2"/>'
glass='<path d="M-6 -9H6C6 -1 3 2 0 2C-3 2 -6 -1 -6 -9ZM0 2V8M-4 8.5H4" fill="none" stroke="#143A2D" stroke-width="1.8" stroke-linejoin="round"/>'
um='<path d="M-8 0A8 8 0 0 1 8 0ZM0 0V7A2 2 0 0 0 4 7M0 -8V-10" fill="none" stroke="#143A2D" stroke-width="1.8" stroke-linejoin="round"/>'
s=badge(46,42,24,I)+name(46,79,11,I)
for i,g in enumerate((f'<path d="M-5 8V-6M-8.5 -2.5L-5 -7L-1.5 -2.5M5 8V-6M1.5 -2.5L5 -7L8.5 -2.5M-9 9.5H9" fill="none" stroke="{I}" stroke-width="1.8"/>',glass,um)):
    s+=f'<g transform="translate({96+i*24},56)"><rect x="-10.5" y="-14" width="21" height="27" rx="2" fill="none" stroke="{I}" stroke-width="1"/><g transform="scale(.86)">{g}</g></g>'
art('ship',1.67,1.07,s,'#C79F74')

# ---- save: SCALE and soft edge for the large gold pattern used by the magnetic box video
JOBS=[(n,1,0,s) for n,s in A.items()]+[('foil_hd',4,.6,A['foil_mask'])]
json.dump(JOBS,open(HERE+'made/jobs.json','w'))
JS="""const {chromium}=require('playwright'),fs=require('fs'),H=process.argv[1];(async()=>{const b=await chromium.launch();
const M='@font-face{font-family:Manrope;src:url(data:font/ttf;base64,'+fs.readFileSync(H+'fonts/Manrope.ttf').toString('base64')+');font-weight:200 800}';
for(const [n,k,soft,s] of JSON.parse(fs.readFileSync(H+'made/jobs.json'))){const [,w,h]=s.match(/width="(\\d+)" height="(\\d+)"/);const p=await b.newPage({viewport:{width:+w,height:+h},deviceScaleFactor:k});
await p.setContent('<style>'+M+'body{margin:0;background:'+(soft?'#000':'transparent')+'}svg{display:block;filter:'+(soft?'blur('+soft+'px)':'none')+'}</style>'+s);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:H+'made/'+n+'.png',omitBackground:!soft})}await b.close()})()"""
r=subprocess.run(['node','-e',JS,HERE],capture_output=True,text=True);print(r.stderr[:600]);os.remove(HERE+'made/jobs.json')
