# Draws the "fold a box" game on the home page (assets/fold/).
import os,sys;ROOT=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,ROOT+"/code")
BOXES={"carton":73,"tuck":73,"mailer":55,"shoe":55}   # box: how many pictures. Each fold is 18 pictures.
MOVING=dict(samples=8,pct=144)    # while a flap moves
STILL=dict(samples=12,pct=200)    # extra sharp, where the box comes to rest
if __name__=="__main__":
    os.chdir(ROOT);a=sys.argv[1:]
    if not a or a[0] not in("test","all","save"):sys.exit("python draw.py test mailer 30   quick small picture number 30 in out/test/\npython draw.py all mailer       draw the whole box and save it in ready/ (slow; carries on where it stopped)\npython draw.py save mailer      save again from pictures already drawn\n\nBoxes: "+", ".join(BOXES))
    import fold,save
    for n in a[1:2] or (list(BOXES) if a[0]!="test" else ["mailer"]):
        N=BOXES[n]
        if a[0]=="test":getattr(fold,n)([int(x) for x in a[2:]] or [N-1],samples=4,pct=40,out="out/test");continue
        if a[0]=="all":
            for out,which,k in((f"out/moving/{n}",range(N),MOVING),(f"out/still/{n}",range(0,N,18),STILL)):
                todo=[i for i in which if not os.path.exists(f"{out}/{i:03d}.png")]
                if todo:getattr(fold,n)(todo,out=out,**k)
        save.box(f"out/moving/{n}",f"ready/{n}/",1296,74);save.box(f"out/still/{n}",f"ready/{n}/hd/",1800,82);print("Saved: ready/"+n)
