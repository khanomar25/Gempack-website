# "Fold the box": flat blanks made of hinged panels that fold up step by step.
# python fold.py carton "range(73)"   -> seq_fold_carton/000.png ...
import sys;sys.path.insert(0,'.')
import bpy,math,styles,bags
from mathutils import Vector
from styles import *
from seq import ez,clear_floor,camset
import seq
def frames(out,N,step,which,res,samples,pct):
    sc=bpy.context.scene;sc.cycles.use_adaptive_sampling=False;sc.cycles.adaptive_threshold=.05;sc.cycles.adaptive_min_samples=4;sc.cycles.diffuse_bounces=2;sc.cycles.glossy_bounces=2
    sc.cycles.denoising_prefilter='FAST';seq.frames(out,N,step,which,res,samples,pct)
rad=math.radians;STEP=18 # pictures per tap
E_=.0015 # panels stop this short of a fold, so two surfaces never lie on top of each other
def slab(w,h,t,out,inn,edge,flute='y',cut=0,y0=0):
    """panel lying flat, inside face up: hinge along x at y=0 on the outside face (z=0), reaching to y=h.
    cut slants the two free corners; edges across the flutes show the waves"""
    v=[(0,y0),(w,y0),(w-cut,h),(cut,h)];P=[(x,y,0) for x,y in v]+[(x,y,t) for x,y in v]
    F=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
    me=bpy.data.meshes.new('p');me.from_pydata(P,[],F);u=me.uv_layers.new()
    for m in(out,inn,edge,styles.KR if edge is styles.EDGE else edge):me.materials.append(m)
    if edge is styles.EDGE and out is not styles.KR:me.materials[3]=out
    for i,p in enumerate(me.polygons):
        if i<2:
            p.material_index=i
            for l,k in zip(p.loop_indices,p.vertices):x,y,_=P[k];u.data[l].uv=(x/w,y/h)
        else:
            along=i in(2,4);wave=along==(flute=='y');p.material_index=2 if wave and i!=2 else 3;L=w if along else h
            for l,c in zip(p.loop_indices,((0,0),(1,0),(1,1),(0,1))):u.data[l].uv=(c[0]*L/(16*t) if edge is styles.EDGE else c[0],c[1])
    o=bpy.data.objects.new('p',me);bpy.context.collection.objects.link(o)
    b=o.modifiers.new('b','BEVEL');b.width=t*.12;b.segments=2;b.limit_method='WEIGHT'
    me.attributes.new('bevel_weight_edge','FLOAT','EDGE');soft(o,range(2,6))
    return o
def soft(o,sides):
    "round only the cut edges, never the folds"
    me=o.data;keep={tuple(sorted(k)) for i in sides for k in me.polygons[i].edge_keys if (k[0]<4)==(k[1]<4)};d=me.attributes['bevel_weight_edge'].data
    for e in me.edges:d[e.index].value=1.0 if tuple(sorted(e.vertices)) in keep else 0.0
def edge_is_wave(m):return m[2] is styles.EDGE
class Panel:
    def __init__(s,w,h,mats,t,parent=None,side='top',flute='y',cut=0,inset=0,back=0,short=False,loc=(0,0,0),face=None):
        "side: which edge of the parent it hangs on; inset: gap at both ends; back: hinge moved this far back into the parent"
        s.w,s.h,s.t,s.mats=w,h,t,mats;
        s.free={3,4,5} if parent else {2,3,4,5}
        if parent:
            n={'bottom':2,'right':3,'top':4,'left':5}[side];ax,dd={2:(1,E_),3:(0,-E_),4:(1,-E_),5:(0,E_)}[n];P=parent.o.data
            if n in parent.free:
                parent.free.discard(n);soft(parent.o,parent.free)
                if edge_is_wave(mats):P.polygons[n].material_index=3 # a fold, not a cut
                if short or not back: # short: the parent stops at this flap, so the outer flap can lie on top
                    for i in P.polygons[n].vertices:P.vertices[i].co[ax]+=dd*(back/E_+1 if short else 1)
        out,inn,edge=mats;s.e=empty(loc);s.k=0
        if parent:
            s.e.parent=parent.e;W,H=parent.w,parent.h;i=inset
            s.k={'top':0,'bottom':180,'right':-90,'left':90}[side]
            s.e.location={'top':(i,H-back,0),'bottom':(W-i,back,0),'right':(W-back,H-i,0),'left':(back,i,0)}[side];s.e.rotation_euler=(0,0,rad(s.k))
        s.o=slab(w,h,t,face or out,inn,edge,flute,cut,(back if back and not short else E_) if parent else 0);soft(s.o,s.free);s.o.parent=s.e
    def fold(s,a):s.e.rotation_euler=(rad(a),0,rad(s.k))
def start():
    bags.go('#EDF7F1',1.05);clear_floor();styles.std();bpy.context.scene.cycles.use_persistent_data=True;fine(styles.KR)
def fine(m):
    "finer paper fibres, running one way"
    for n in m.node_tree.nodes:
        if n.type=='MAPPING' and n.inputs['Scale'].default_value[2]==5:n.inputs['Scale'].default_value=(1.6,8,5)
    return m
def lerp(a,b,k):return tuple(x+(y-x)*k for x,y in zip(a,b))
def art(m,flip=False,turn=False):
    "print direction on the outside of a panel"
    nt=m.node_tree;t=[n for n in nt.nodes if n.type=='TEX_IMAGE'][0];c=nt.nodes.new('ShaderNodeTexCoord');p=nt.nodes.new('ShaderNodeMapping')
    if flip:p.inputs['Scale'].default_value=(1,-1,1);p.inputs['Location'].default_value=(0,1,0)
    if turn:p.inputs['Scale'].default_value=(-1,1,1);p.inputs['Location'].default_value=(1,0,0)
    nt.links.new(c.outputs['UV'],p.inputs[0]);nt.links.new(p.outputs[0],t.inputs[0]);return m
# ---- a glued tube that arrives flat: open it, close the near end, stand it up, close the top
def tube(L,W,H,t,mats,front,ends,cams,which,samples,pct,out,flute='y',turn=-24):
    base=empty((0,0,0),turn);tip=empty();tip.parent=base;body=empty();body.parent=tip
    a=Panel(L,H,mats,t,flute=flute);a.e.parent=body                                   # lies on the table, ends up as the back
    b=Panel(H,W,mats,t,a,'right',flute='x');d=Panel(H,W,mats,t,a,'left',flute='x')     # the two sides
    c=Panel(H,L-.003,mats,t,b,'top',flute='x')                                             # ends up as the front
    if front: # the print sits on the outside of the front panel
        x,y,e=.0015,.02,-.0012;q=quad([(y,y,e),(H-y,y,e),(H-y,L-y,e),(y,L-y,e)],front,c.e,0,((1,1),(1,0),(0,0),(0,1)));q.name='print'
    E=ends(a,b,c,d)
    def step(f):
        s=f*4;k=[max(0,min(1,s-i)) for i in range(4)]
        th=1.3+88.7*ez(0,.95,k[0]);up=2.15*t*max(0,(90-th)/90);c.e.location.z=d.e.location.z=up;b.fold(th);c.fold(180-th);d.fold(180-th)
        E('near',k[1]);E('far',k[3])
        u=ez(.05,.92,k[2]);an=90*u;tip.rotation_euler=(rad(an),0,0)
        # roll over the near bottom edge, then sit in the middle
        body.location=(-(L/2+W/2*(1-ez(0,1,k[0]))),0,0);tip.location=(0,-H/2+(H/2-W/2+W)*u,0)
        g=ez(0,1,k[0])*.35+ez(0,1,k[2])*.65;m=ez(0,1,k[3]);l0,l1,l2=cams;A=[lerp(lerp(l0[i],l1[i],g),l2[i],m) for i in(0,1)];q=l0[2]+(l1[2]-l0[2])*g;camset(A[0],A[1],q+(l2[2]-q)*m)
    frames(out,4*STEP+1,step,which,(900,800),samples,pct)
def carton(which,samples=12,pct=100,out='seq_fold_carton'):
    start();L,W,H,t=2.0,1.5,1.35,.045;M=(styles.KR,styles.KR,styles.EDGE)
    def ends(a,b,c,d):
        F={}
        for end in('near','far'):
            A='bottom' if end=='near' else 'top';B={'near':'left','far':'right'}
            g=.004;big=[Panel(L-2*g,W/2-.004,M,t,a,A,inset=g)];small=[]
            # on b, c and d the tube runs along local x: near end is x=H for b and c, x=0 for d
            nb,nd=('right','left') if end=='near' else ('left','right')
            big.append(Panel(L-2*g,W/2-.004,M,t,c,nb,inset=g))
            small+= [Panel(W-2*g-.04,W/2-.004,M,t,b,nb,inset=g+.02,back=t+.002,short=True),Panel(W-2*g-.04,W/2-.004,M,t,d,nd,inset=g+.02,back=t+.002,short=True)]
            F[end]=(small,big)
        def E(end,k):
            s,b=F[end];lean=0
            for i,p in enumerate(s):p.fold(90*ez(.02+.06*i,.5+.06*i,k)*1.0)
            b[0].fold(90*ez(.40,.86,k));b[1].fold(90*ez(.5,.98,k))
        return E
    tube(L,W,H,t,M,KL2('kraft_logo'),ends,(((.0,-9.6,7.4),(0,-.15,.1),62),((.0,-9.2,4.2),(0,-.05,.86),64),((.0,-9.2,4.2),(0,-.05,.66),80)),which,samples,pct,out)
def KL2(img):
    return fine(kraft(img))
def tuck(which,samples=12,pct=100,out='seq_fold_tuck'):
    start();L,W,H,t=1.0,.62,2.0,.016;g1=mat('tg','#12352A',rough=.45);g2=mat('ti','#F3F1EA',rough=.7);M=(g1,g2,g2)
    def ends(a,b,c,d):
        F={}
        for end in('near','far'):
            A='bottom' if end=='near' else 'top';nb,nd=('right','left') if end=='near' else ('left','right')
            lid=Panel(L-.004,W-.004,M,t,a,A,inset=.002);tab=Panel(L-.05,.24,M,t,lid,'top',inset=.019,cut=.05)
            F[end]=([Panel(W-.05,L*.42,M,t,b,nb,inset=.025,back=t+.001,cut=.05,short=True),Panel(W-.05,L*.42,M,t,d,nd,inset=.025,back=t+.001,cut=.05,short=True)],lid,tab)
        def E(end,k):
            s,lid,tab=F[end]
            for i,p in enumerate(s):p.fold(90*ez(.02+.06*i,.44+.06*i,k))
            tab.fold(86*ez(.3,.62,k)+4*ez(.8,1,k));lid.fold(90*ez(.42,.99,k))
        return E
    tube(L,W,H,t,M,mat('tf',img='cos2',rough=.45),ends,(((0,-9.4,7.2),(0,-.25,.05),74),((0,-9.2,3.6),(0,-.05,1.16),70),((0,-9.2,3.6),(0,-.05,.98),84)),which,samples,pct,out,turn=-26)
# ---- mailer: walls up, sides over, lid down
def mailer(which,samples=12,pct=100,out='seq_fold_mailer'):
    start();w,d,h,t=2.4,1.65,.58,.04;K=styles.KR;M=(K,K,styles.EDGE);g=.012;base=empty((0,-.1,0),-22)
    b=Panel(w,d,M,t,flute='x');b.e.parent=base;b.e.location=(-w/2,-d/2,0)
    fr=Panel(w-2*t,h,M,t,b,'bottom',flute='x',inset=t,back=0);bk=Panel(w-2*t,h+t+.002,M,t,b,'top',flute='x',inset=t)
    tabs=[Panel(h-t-.03,.5,M,t,p,s,flute='y',inset=.015,back=0,cut=.05) for p in(fr,bk) for s in('left','right')]
    sd=[Panel(d,h,M,t,b,s,flute='y') for s in('left','right')];ov=[Panel(d-2*t-.02,h-.01-t,M,t,p,'top',inset=t+.01,flute='y') for p in sd];br=ov
    lw,ld=w,d;lid=Panel(lw,ld,M,t,bk,'top',flute='x',inset=-t)
    q=quad([(.03,.03,-.0012),(lw-.03,.03,-.0012),(lw-.03,ld-.03,-.0012),(.03,ld-.03,-.0012)],KL2('kraft_logo'),lid.e,0,((0,1),(1,1),(1,0),(0,0)));q.name='print'
    lip=Panel(w-4*t-.08,h-.1,M,t,lid,'top',flute='x',inset=2*t+.04,cut=.06,back=t+.006);ears=[Panel(ld-.2,.36,M,t,lid,s,flute='y',inset=.1,cut=.12,back=2*t+.008) for s in('left','right')]
    def step(f):
        s=f*3;k=[max(0,min(1,s-i)) for i in range(3)]
        x=ez(.12,.95,k[0]);fr.fold(90*x);bk.fold(90*x)
        for p in tabs:p.fold(90*ez(.0,.62,k[0]))
        for i,(p,o) in enumerate(zip(sd,ov)):
            p.fold(90*ez(.0+.1*i,.55+.1*i,k[1]));o.fold(90*ez(.18+.1*i,.62+.1*i,k[1])+90*ez(.45+.1*i,.9+.1*i,k[1]));o.e.location.z=(2*t+.003)*max(0,o.e.rotation_euler[0]/rad(90)-1)
        lid.fold(14*ez(.3,1,k[0])+76*ez(.2,.97,k[2]));lip.fold(90*ez(.0,.5,k[2]))
        for e in ears:e.fold(88*ez(.0,.42,k[2]))
        z=ez(0,1,k[0])*.35+ez(0,1,k[2])*.65;camset(lerp((0,-9.6,7.6),(0,-9.2,5.0),z),lerp((0,.55,.0),(0,-.02,.28),z),59+25*z)
    frames(out,3*STEP+1,step,which,(900,800),samples,pct)
# ---- shoe box: fold the base, fold the lid, put the lid on
def shoe(which,samples=12,pct=100,out='seq_fold_shoe'):
    start();w,d,h,t=2.15,1.35,.78,.034;K=styles.KR;M=(K,K,styles.EDGE)
    gr=mat('lg','#12352A',rough=.55);G=(gr,K,styles.EDGE);top=mat('lt',img='lid_green',rough=.5)
    def blank(w,d,h,M,parent,face=None):
        p=Panel(w,d,M,t,flute='x');p.e.parent=parent;p.e.location=(-w/2,-d/2,0)
        lo=[Panel(w,h,M,t,p,s,flute='x') for s in('bottom','top')];sh=[Panel(d-2*t,h-.004,M,t,p,s,flute='y',inset=t) for s in('left','right')]
        tb=[Panel(h-.05,.42,M,t,q,s,flute='y',inset=.02,cut=.05,back=t+.002) for q in lo for s in('left','right')]
        def F(k):
            for q in tb:q.fold(90*ez(.0,.5,k))
            for q in lo:q.fold(90*ez(.12,.72,k))
            for q in sh:q.fold(90*ez(.45,.98,k))
        return F
    A=empty((0,-1.05,0),-20);fa=blank(w,d,h,M,A)
    lh=.42;lw,ld=w+2*t+.03,d+2*t+.03;C=empty((0,0,0));fc=blank(lw,ld,lh,G,C)
    q=quad([(-lw/2+.02,-ld/2+.02,-.0012),(lw/2-.02,-ld/2+.02,-.0012),(lw/2-.02,ld/2-.02,-.0012),(-lw/2+.02,ld/2-.02,-.0012)],top,C,0,((1,0),(0,0),(0,1),(1,1)));q.name='print'
    def step(f):
        s=f*3;k=[max(0,min(1,s-i)) for i in range(3)]
        fa(k[0]);fc(k[1]);up=lh*math.sin(rad(90*ez(.12,.72,k[1])))+t
        go=ez(.12,.74,k[2]);rise=ez(.0,.42,k[2]);drop=ez(.55,.98,k[2]);sit=h+t+.004;hi=h+lh+.42
        z=up+(hi-up)*rise+(sit-hi)*drop
        A.location=(0,-1.05+1.0*ez(.1,.95,k[2]),0);p=lerp((0,1.75,0),A.location,go)
        C.location=(p[0],p[1],z);C.rotation_euler=(0,rad(180),rad(-20)) # upside down: the printed side is up
        v=ez(0,1,k[1])*.2+ez(0,1,k[2])*.8;camset(lerp((0,-9.8,8.2),(0,-9.2,4.9),v),lerp((0,.3,0),(0,-.05,.38),v),57+21*v)
    frames(out,3*STEP+1,step,which,(900,800),samples,pct)
if __name__=='__main__':globals()[sys.argv[1]](eval(sys.argv[2]),**(eval(sys.argv[3]) if len(sys.argv)>3 else {}))
