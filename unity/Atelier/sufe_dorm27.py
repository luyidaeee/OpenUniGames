"""Exterior of residence 27 and the Guoding end of the Wuchuan underpass.
The two-storey plinth, terracotta ribs and screened openings follow the
welcome photograph. Floor count and grid are a visual approximation.
"""
from math import cos, pi, sin
from random import Random

from sufe_colleges import hedge, tree, bicycle
from sufe_yingxian import ink

RED="b55345"
DARK_RED="793b36"
METAL="343b42"
SILL="ecd192"
STONE="e9deca"
BASE=4.69
PITCH=1.67
# In the entrance frame, east of the path's bend on the south end of the tower.
EXIT_X, EXIT_Z = 16.62, -.44
EXIT_W, EXIT_D = 4.32, 6.58


def bay(p,x,y,width,z,seed,stair=False):
    """One set of dark sliding sashes behind a pale recessed guard panel."""
    glass=("58798c","47677c","718793","516577","617782")
    ink(p,x,y+.811,z,width,1.55,METAL)
    for i in range(4):
        u=x+(i-1.5)*width/4
        tint=glass[(seed+int(i>1))%len(glass)]
        if (seed+i*7)%23==0:
            tint="d9c4a0"
        ink(p,u,y+.927,z-.012,width/4-.033,1.104,tint,"Window")
        if (seed+3*i)%13==0:
            ink(p,u,y+1.223,z-.016,width/4-.047,.486,"a8b5b7")
    ink(p,x,y+1.294,z-.019,width,.032,METAL)
    if stair:
        ink(p,x,y+.232,z-.026,width,.465,RED)
        return
    p.slab((x,y+.063,z-.163),(width+.067,.155,.434),RED,"Card",DARK_RED)
    ink(p,x,y+.331,z-.313,width,.38,SILL)
    for k in range(4):
        ink(p,x,y+.204+.086*k,z-.322,width,.019,"876c52")
    for k in (-1,0,1):
        ink(p,x+k*width*.266,y+.334,z-.33,.025,.414,METAL)
    p.slab((x,y+.539,z-.33),(width,.036,.043),"655851")


def upper(p,span,n,rows,short):
    # Deep grille stacks at the corners and a jog in the long elevation.
    edge=.72 if short else .806
    pitch=(span-2*edge)/n
    height=rows*PITCH
    for hand in (-1,1):
        u=hand*(span-edge)/2
        p.slab((u,height/2,.116),(edge,height,.252),RED,"Card",DARK_RED)
        for j in range(rows):
            y=(j+.5)*PITCH
            ink(p,u,y,-.021,edge-.129,PITCH-.142,METAL)
            for k in range(8):
                ink(p,u,y+(k-3.5)*.163,-.032,edge-.141,.037,"535459")
    for i in range(n):
        start=(i-n/2)*pitch
        stair=not short and i==2
        z=.274 if stair else .435 if i<2 and not short else .315
        for j in range(rows):
            bay(p,start+pitch/2,j*PITCH,pitch-.098,z,17*i+3*j+int(short),stair)
        p.slab((start+pitch/2,height+.112,z-.129),(pitch,.391,.528),RED,"Card",DARK_RED)
    for i in range(n+1):
        x=(i-n/2)*pitch
        p.slab((x,height/2+.117,.15),(.132,height+.238,.598),RED,"Card",DARK_RED)
        ink(p,x+.035,height/2+.117,-.152,.025,height+.214,"d27a5c")
        if i%3==1:
            p.slab((x+.102,height/2,.082),(.054,height,.066),"d5b18f")


def lobby(book,s,p,z):
    q=book.part("Dorm27Lobby",(0,0,z),parent=p)
    w=s.w
    q.slab((0,.051,-.645),(w+.62,.048,3.447),"c6b9a5","Kraft")
    # The ashlar arcade sets the residential doors back under the tower.
    for i in range(-9,10):
        q.slab((i,.077,-.651),(.015,.004,3.42),"a59885")
    for i in range(3):
        q.slab((0,.078,-.43-.729*i),(w+.6,.006,.016),"a59885")
    for k in (-1,1):
        for i in range(3):
            x=k*(2.15+i*3.31)
            q.slab((x,BASE/2,.264),(.477,BASE,.762),STONE,"Card","d2c0a7")
            q.slab((x,.254,.242),(.499,.46,.828),"7b7773")
            for j in range(1,8):
                ink(q,x,.574*j,-.124,.475,.018,"aa9e8d")
        for j in (0,1):
            for i in range(2):
                x=k*(3.783+i*3.31)
                y=1.257+j*2.045
                ink(q,x,y,.883,2.827,1.359,METAL)
                for n in range(5):
                    ink(q,x+(n-2)*.542,y,.868,.507,1.226,"4a626b","Window")
                ink(q,x,y+.343,.847,2.817,.044,METAL)
        # Parcel lockers with a separate terminal and handle on each door.
        x=k*5.101
        q.slab((x,.865,.301),(2.32,1.651,.588),"515b60")
        for col in range(6):
            for row in range(5):
                u=x+(col-2.5)*.377
                v=.242+row*.31
                terminal=(col==2 and row==3)
                ink(q,u,v,-.008,.351,.291,"304b58" if terminal else "cbc8be")
                ink(q,u+.084,v+.047,-.015,.124,.048,"54bed3" if terminal else "868882")
    q.slab((0,1.357,.656),(3.73,2.668,.137),METAL)
    for i in (-1.5,-.5,.5,1.5):
        ink(q,i*.896,1.383,.58,.852,2.43,"446270","Window")
        ink(q,i*.896,1.15,.552,.848,.092,"bfae88")
    for k in (-1,1):
        q.slab((k*.115,1.373,.486),(.032,.746,.086),"e6d1ad")
    q.slab((0,2.788,-.022),(4.87,.139,1.8),METAL)
    for i in range(-3,4):
        q.slab((i*.685,2.716,-.028),(.044,.082,1.79),"7f837e")
    plate=book.part("Plate_Dorm27",(0,3.147,z-.817),parent=p)
    plate.slab((0,0,0),(4.82,.713,.202),"823e31","Book",DARK_RED)
    for k in (-1,1):
        plate.slab((0,k*.316,-.108),(4.784,.024,.018),SILL)
    q.slab((0,BASE-.104,.372),(w-.012,.225,1.31),DARK_RED)
    for k in (-1,1):
        hedge(q,k*7.644,-.196,2.329,"7d483f",Random(704+k))
        book.block((k*7.644,0,z-.196),2.33,.489,.55,parent=p)


def canopy(q):
    q.slab((0,.055,.24),(8.97,.058,10.94),"c0bcb0","Kraft")
    for i in range(-5,6):
        q.slab((i*.793,.086,.24),(.014,.003,10.935),"a19d94")
        q.slab((0,.086,i*.913),(8.958,.003,.01),"a19d94")
    for i in range(4):
        q.slab((0,.132+i*.092,i*.092),(4.32-i*.134,.107,6.57-i*.184),
               "dad5c9","Card","a9a69d")
    for i in range(-12,13):
        q.slab((i*.146,.469,-2.653),(.133,.011,.078),SILL if i%2 else METAL)
    # Recessed landing, glass sides and descending handrails in silhouette.
    q.slab((0,1.476,2.951),(4.05,2.12,.437),"202834")
    q.slab((0,.479,1.541),(3.727,.029,2.653),"354858")
    for i in range(7):
        q.slab((0,.5,.364+i*.235),(3.569,.017,.029),"77888d")
    for x in (-1.397,0,1.397):
        q.slab((x,.728,1.287),(.129,.468,2.343),"8d9292")
        q.stroke([(x,.627,.09),(x,1.006,.115),(x,1.113,.258),
                  (x,1.146,.486),(x,1.146,1.33),(x,.603,2.462)],.091,"242b38")
    # The two steel ribs flare into the cantilever over the granite steps.
    for k in (-1,1):
        x=k*1.936
        q.slab((x,.668,1.176),(.368,.436,4.207),"a9aaa3")
        q.slab((x,1.927,1.754),(.077,2.178,2.809),"577577","Window")
        def rib(y,a,b,top,c,d):
            q.panel([(x-.123,y,a),(x-.123,y,b),(x-.123,top,d),(x-.123,top,c)],
                    (.246,0,0),METAL,"Card","262d34")
        for j in range(10):
            def arc(t):
                return .871+2.662*sin(t), -.643-1.689*(1-cos(t)), -.292-.855*(1-cos(t))
            rib(*arc(j*pi/20),*arc((j+1)*pi/20))
        rib(.873,-.593,-.237,3.448,1.333,1.782)
        rib(2.313,.58,.906,1.889,3.065,3.245)
        rib(.87,2.938,3.235,1.921,2.98,3.265)
        # Slim rail returns along each side of the stair landing.
        for i in range(3):
            q.rod((x,.301,-1.11-i*.739),(x,1.143,-1.11-i*.739),.026,"868684",n=6)
        for height in (.712,.932,1.143):
            q.rod((x,height,-.929),(x,height,-2.614),.024,"818486",n=6)
    q.slab((0,3.597,-.531),(4.366,.204,3.848),METAL,"Card","293039")
    q.panel([(-2.18,3.493,1.384),(2.18,3.493,1.384),(2.18,1.884,3.38),
             (-2.18,1.884,3.38)],(0,.2,0),METAL,"Card","252d37")
    for i in (-1,1):
        for j in (-1.794,-.333):
            q.rod((i,3.47,j),(i,3.501,j),.103,"fef3cc",n=10)
    q.slab((0,2.855,-.42),(3.772,.686,.216),"1c2837")
    q.slab((0,3.302,-.398),(3.771,.226,.112),"3a4149")
    q.slab((-1.492,2.858,-.54),(.421,.411,.039),"b5995e")
    q.slab((0,2.512,-.392),(3.676,.079,.23),"969c9d")


def portal(book,s,p,z):
    """The signed entry faces the inside of Guoding campus."""
    centre=(EXIT_X,0,z+EXIT_Z)
    q=book.part("WuchuanPassage",centre,(0,180,0),parent=p)
    book.block(centre,EXIT_W,EXIT_D,3.76,parent=p)
    canopy(q)
    # Low pale service block beside the portal.
    q.slab((-2.999,1.412,1.344),(1.623,2.701,3.849),"dcdcd1","Kraft","aca89c")
    q.slab((-2.999,2.792,1.344),(1.716,.089,3.917),"bdc1bd")
    for u in (-3.32,-2.648):
        ink(q,u,1.229,-.589,.593,2.24,"a29e91")
        ink(q,u,1.226,-.604,.527,2.154,"d8d4ca")
        ink(q,u-.149,1.163,-.617,.118,.043,METAL)
    book.block((EXIT_X+2.999,0,z+EXIT_Z-1.344),1.63,3.861,2.8,parent=p)
    hedge(q,-3.186,-1.283,1.659,"734337",Random(27))
    book.block((EXIT_X+3.186,0,z+EXIT_Z+1.283),1.68,.49,.51,parent=p)
    # The racks line the sides, outside both the stairs and the through path.
    for k,x in enumerate((-4.482,2.965)):
        for i in range(6):
            v=-2.443+i*.622
            at=(x+(i%2)*.086,.084,v)
            rot=(0,12+(-1)**i*11+(180 if i%3==0 else 0),0)
            name=f"PassageCycle{k}_{i}"
            if k==i==0:
                model=book.part(name,at,rot,parent=q)
                bicycle(model)
            else:
                book.link(model,name,at,rot,q)
        book.block((EXIT_X-x,0,z+EXIT_Z+.876),1.453,3.656,.896,parent=p)
        q.slab((x,.059,-.909),(1.709,.051,4.037),"b6b1a7","Kraft")
    tree(q,-5.63,-.385,Random(402),1.044)
    book.block((EXIT_X+5.63,0,z+EXIT_Z+.385),.353,.35,3.33,parent=p)
    hedge(q,-5.928,.51,2.818,"60794e",Random(407))
    book.block((EXIT_X+5.928,0,z+EXIT_Z-.51),2.821,.488,.57,parent=p)


def dorm27(book,s,p):
    w,d=s.w,s.d
    z=-d/2
    rows=s.floors-2
    height=rows*PITCH
    roof=BASE+height
    book.block((0,0,0),w,d,roof+.32,parent=p)
    p.slab((0,BASE/2,.32),(w-1.28,BASE,d-1.16),STONE,"Kraft")
    p.slab((0,.262,.32),(w-1.235,.522,d-1.115),"696865")
    p.slab((0,BASE+height/2,0),(w-.91,height,d-1.038),DARK_RED)
    for angle in (0,90,180,270):
        side=angle%180!=0
        span,depth=(d,w) if side else (w,d)
        face=book.part("Dorm27Face"+str(angle),(0,BASE,0),(0,angle,0),parent=p)
        face.local((0,0,-depth/2))
        upper(face,span,6 if side else 12,rows,side)
        if angle:
            p.local(rot=(0,angle,0))
            offset=-depth/2+(.638 if side else .255)
            for i in range(1,8):
                ink(p,0,i*.572,offset,span-1.476,.021,"ac9c85")
            for j in (1.49,3.43):
                for k in range(2 if side else 6):
                    x=(k-(.5 if side else 2.5))*2.782
                    ink(p,x,j,offset-.013,2.295,1.075,METAL)
                    for t in range(4):
                        ink(p,x+(t-1.5)*.553,j,offset-.026,.517,.984,"516574","Window")
    p.local()
    p.slab((0,roof+.047,0),(w-.099,.117,d-.115),"96867a")
    p.slab((-2.354,roof+.542,.325),(4.69,.922,2.873),"ae5b46")
    p.slab((-2.354,roof+1.042,.325),(4.824,.105,3.026),"decab5")
    for k in (-1,1):
        for hand in (-1,1):
            p.slab((k*(w-.321)/2,BASE+height/2,hand*(d-.321)/2),
                   (.38,height+.32,.38),RED,"Card",DARK_RED)
    lobby(book,s,p,z)
    portal(book,s,p,z)
    tree(p,-8.932,z-3.077,Random(277),1.092)
    book.block((-8.932,0,z-3.077),.35,.35,3.19,parent=p)
    # A curved lamp on the pavement edge, as seen in the welcome photo.
    x=-5.866
    v=z-2.797
    p.rod((x,.04,v),(x,.46,v),.12,"656366",n=9,top=.083)
    p.rod((x,.46,v),(x,4.894,v),.067,"adafa7",n=8,top=.051)
    p.stroke([(x,4.879,v),(x+.066,5.091,v),(x+.193,5.204,v),(x+.64,5.271,v)],.098,"abb1b1")
    p.slab((x+.755,5.279,v),(.6,.126,.236),"8e999d")
    p.slab((x+.764,5.209,v),(.494,.041,.178),"fff4d6")
    book.block((x,0,v),.245,.245,5.19,parent=p)


