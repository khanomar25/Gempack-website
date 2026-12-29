import math
I=__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/../assets/images/'
H=dict(A=4.8,C=3.8,B=2.8,E=1.5,F=.8);W=dict(A=8.6,C=7.7,B=6.4,E=3.4,F=2.4);K=8;LT=3.2
def wave(y,h,w,width):
    n=int(width/ (w*K/16));a=(h*K-LT)/2-1.2;return 'M'+'L'.join(f'{i*w*K/16:.1f} {y+a*math.cos(i*math.pi/8):.1f}' for i in range(n+2))
def board(fl,width):
    y=LT/2+1;o=[];lines=[y]
    for f in fl:
        h=H[f]*K;o.append(f'<path d="{wave(y+h/2,H[f],W[f],width)}" fill="none" stroke="#2E7D5B" stroke-width="2.4" stroke-linejoin="round"/>');y+=h;lines.append(y)
    o+=[f'<path d="M0 {l:.1f}H{width}" stroke="#12352A" stroke-width="{LT}"/>' for l in lines]
    return y+LT/2+1,''.join(o)
def save(n,fl,width,box=None):
    h,b=board(fl,width);T=box or h;dy=(T-h)/2
    open(I+n+'.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{T:.0f}" viewBox="0 0 {width} {T:.0f}"><g transform="translate(0 {dy:.1f})">{b}</g></svg>\n')
for f in H:save('flute-'+f.lower(),[f],320,44)
save('ply-3',['C'],400,104);save('ply-5',['B','C'],400,104);save('ply-7',['C','B','C'],400,104)
open(I+'board-solid.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" width="400" height="44" viewBox="0 0 400 44"><rect y="19.6" width="400" height="4.8" fill="#12352A"/></svg>\n')
save('board-f',['F'],400,44);save('board-e',['E'],400,44)
