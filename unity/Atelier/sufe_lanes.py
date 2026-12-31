"""Jingsi dormitory courts and the Green Leaf pedestrian street.

Keep the school's six separate doorways. Local Z is positive into the house.
Outdoor coordinates are relative to the front of Dorm12 or FirstMeal.
"""
from math import sin, cos, pi
from random import Random

from sufe_colleges import tree, hedge, bicycle, glass, doorway
from sufe_yingxian import ink

BONE="f5ecd6"
SHADE="c4baa4"
IRON="35454a"
MOSS="28685c"
RUST="9d4636"
WOOD="a66040"
BRASS="e7bb70"
PITCH=1.765
LOBBY=2.61


def balcony(p,x,y,z,w,i):
    # The two bays share a slab and a low wall with a recessed steel railing.
    p.slab((x,y+.045,z-.368),(w,.095,.828),BONE,"Card",SHADE)
    p.slab((x,y+.187,z-.746),(w,.238,.095),"e5dfcc")
    p.slab((x,y+.665,z-.756),(w,.041,.057),IRON)
    for j in range(15):
        p.slab((x+(j-7)*(w-.125)/14,y+.47,z-.752),(.021,.36,.025),"63716f")
    for side in (-1,1):
        u=x+side*w*.247
        glass(p,u-.194,y+.739,z-.033,.513,1.288,1,i+side)
        glass(p,u+.294,y+.995,z-.033,.383,.761,1,i+2)
    if i%4:
        p.slab((x-.112,y+1.264,z-.155),(.484,.29,.199),"d8d6cb")
        p.oval((x-.146,y+1.266,z-.258),.109,.109,.014,"87908e",n=9)
        for a in range(3):
            ink(p,x+.051,y+1.192+a*.066,z-.268,.082,.022,IRON)
    if i%5 in (1,2):
        # Towel over the rail. Sparse colours keep the facade legible at range.
        colour=("da907e","79b0bc","efe6c5","7491aa","8f9d74","bc6757")[i%6]
        u=x+(1 if i%2 else -1)*.58
        p.slab((u,y+.471,z-.791),(.36,.433,.022),colour)
        p.slab((u,y+.682,z-.743),(.36,.026,.108),colour)
        ink(p,u,y+.31,z-.805,.358,.022,BONE)
    if i%7==0:
        for j in (-1,1):
            u=x+.224*j
            p.slab((u,y+.367,z-.52),(.229,.251,.203),RUST)
            p.rod((u,y+.49,z-.52),(u+.033,y+.711,z-.539),.131,"598956","Leaf",n=6,top=.063)


def jingsi(book,s,p):
    n=int(s.id[-2:])
    w,d,z=s.w,s.d,-s.d/2
    h=LOBBY+(s.floors-1)*PITCH
    wall=("ede5d4","e3dac7","eadfca")[n%3]
    book.block((0,0,0),w,d,h+.34,parent=p)
    p.slab((0,h/2,.18),(w,h,d-.36),wall,"Kraft",SHADE)
    p.slab((0,LOBBY/2,.025),(w,LOBBY,d-.05),"ccc6b7","Kraft","a8a39a")
    p.slab((0,.189,0),(w+.056,.378,d+.035),"8e8075")
    p.slab((0,h,0),(w+.281,.182,d+.277),BONE,"Card",SHADE)
    p.slab((0,h+.113,0),(w-.24,.051,d-.25),"a4a29a")
    p.slab((w*.246,h+.468,.257),(w*.21,.768,d*.52),wall)
    p.slab((w*.246,h+.887,.257),(w*.21+.17,.103,d*.52+.19),BONE)
    bays=round((w-.24)/2.92)
    span=(w-.198)/bays
    for j in range(bays+1):
        x=span*(j-bays/2)
        p.slab((x,(h+LOBBY)/2,z-.018),(.095,h-LOBBY,.847),BONE,"Card",SHADE)
        if j==bays: continue
        x+=span/2
        if abs(x)>1.55:
            glass(p,x,1.41,z-.071,span*.673,1.391,3,j)
            p.slab((x,.683,z-.051),(span*.749,.087,.204),SHADE)
        for k in range(s.floors-1):
            balcony(p,x,LOBBY+k*PITCH,z+.352,span,j*37+k*13+n*7)
    for k in (-1,1):
        p.slab((k*(w/2-.087),(h+LOBBY)/2,z+.088),(.16,h-LOBBY,.609),wall)
        p.rod((k*(w/2+.052),.167,z+.675),(k*(w/2+.052),h,z+.675),.046,"a59f8e",n=6)
        p.slab((k*(w/2+.017),LOBBY/2,0),(.05,.114,d),"bdb19f")
    p.local(rot=(0,180,0))
    for j in range(bays*2):
        x=(j+.5-bays)*span/2
        for k in range(s.floors):
            y=1.35 if k==0 else LOBBY+(k-.5)*PITCH
            glass(p,x,y,z-.068,.894,.939,2,n+3*j+k)
            p.slab((x,y-.49,z-.047),(.995,.063,.16),"b1a999")
    for j in range(bays):
        p.rod(((j*2+1-bays)*span/2,.164,z-.029),((j*2+1-bays)*span/2,h,z-.029),.035,SHADE,n=6)
    p.local()
    doorway(p,0,z-.064,2.084,.093,2.164)
    for k in (-1,1):
        p.slab((k*1.239,1.091,z-.153),(.186,2.18,.346),BONE)
        p.slab((k*1.224,1.28,z-.347),(.069,.381,.079),"ffe2a4","Window")
    p.panel([(-1.758,2.376,z),(-1.758,2.173,z-1.114),(1.758,2.173,z-1.114),(1.758,2.376,z)],
            (0,.054,0),MOSS,"Card","193e37")
    p.slab((0,2.159,z-1.105),(3.517,.153,.088),MOSS)
    p.slab((0,.067,z-.602),(2.817,.076,1.206),"d2c8b7")
    plate=book.part("Plate_"+s.id,(0,2.349,z-1.122),parent=p)
    plate.slab((0,0,0),(1.828,.455,.097),"265455","Card",IRON)
    for k in (-1,1):
        plate.slab((0,k*.202,-.056),(1.826,.018,.014),BRASS)
    if n==12: court(book,s,p)


def court(book,s,p):
    z=-s.d/2
    rng=Random(12017)
    # A shared canopy straddles both existing garden paths.
    gate=book.part("JingsiGate",(11.48,0,z+.72),parent=p)
    for x in (-2.14,2.14):
        gate.slab((x,1.426,0),(.334,2.852,.585),"b68365","Kraft",RUST)
        gate.slab((x,.24,0),(.46,.48,.698),"826659")
        gate.slab((x,1.887,-.309),(.177,.468,.052),"ffdc97","Window")
        book.block((11.48+x,0,z+.72),.46,.7,2.85,parent=p)
    gate.slab((0,2.948,0),(4.755,.211,1.528),MOSS,"Card","284342")
    gate.slab((0,3.078,0),(4.96,.074,1.659),IRON)
    for i in range(10):
        gate.slab(((i-4.5)*.437,2.773,0),(.085,.173,1.381),"9e6241")
    gate.slab((0,2.766,-.758),(2.413,.707,.105),"275650")
    gate.slab((0,2.451,-.824),(2.277,.028,.017),BRASS)
    ground=book.part("JingsiCourt",(0,0,z),parent=p)
    ground.slab((11.41,.038,1.688),(4.62,.041,5.78),"cfc6b6","Kraft")
    ground.slab((5.18,.043,8.471),(11.519,.036,1.437),"e0d9c5","Kraft")
    for i in range(16):
        ground.slab((-.414+i*.722,.062,8.471),(.017,.003,1.432),"b3a996")
    for i,(x,v,k) in enumerate([(-6,8.1,.87),(-2.11,9.87,.81),(5.4,11.46,.963),
                                  (7.76,6.93,.76),(18.58,6.32,.87),(27.166,9.47,1.03),
                                  (-2.92,21.646,.74),(2.67,21.63,.832),(14.47,21.448,.75),
                                  (22.83,21.56,.9),(28.614,19.95,1.1),(4.71,32.51,.84)]):
        tree(ground,x,v,rng,k)
        book.block((x+.044,0,z+v),.366,.37,2.59,parent=p)
        for a in range(7):
            ground.rod((x+.71*cos(a*.923),.054,v+.597*sin(a*.923)),
                       (x+.71*cos(a*.923),.235,v+.597*sin(a*.923)),.183,
                       ("779742","629159","97ae52")[a%3],"Leaf",n=6,top=.058)
    for x,v,w in [(2.19,11.25,4.11),(2.47,6.858,4.986),(-3.291,7.042,2.853),(21.97,5.807,4.131)]:
        hedge(ground,x,v,w,"547d4c",rng)
        book.block((x,0,z+v),w,.481,.544,parent=p)
    for x in (1.148,3.129):
        for v in (-.177,.177):
            ground.slab((x,.271,10.279+v),(.072,.44,.087),IRON)
        ground.slab((x,.567,10.534),(.077,.823,.072),IRON)
    for j in range(5):
        ground.slab((2.162,.48,10.267+(j-2)*.122),(2.551,.078,.111),WOOD,"Kraft")
    for j in range(3):
        ground.slab((2.162,.687+j*.119,10.532),(2.551,.1,.078),"ae7752","Kraft")
    book.block((2.162,0,z+10.268),2.56,.61,1,parent=p)
    cat(book,ground)
    for i in range(5):
        pos=(24.14+.522*i,.082,4.388)
        angle=(0,81+(i%2)*9,0)
        if i==0:
            cycle=book.part("JingsiCycle0",pos,angle,parent=ground)
            bicycle(cycle)
        else: book.link(cycle,"JingsiCycle"+str(i),pos,angle,ground)
    book.block((25.181,0,z+4.388),2.549,1.457,1,parent=p)

def cat(book,ground):
    # A small folded ginger cat on the slatted bench.
    q=book.part("JingsiCat",(2.723,.526,10.228),(0,-14,0),parent=ground)
    def shape(x,y,z,rx,ry,rz,colour):
        for j in range(6):
            def row(i):
                a=pi*((i+.03)/6.06-.5)
                return [(x+rx*cos(a)*cos(k*pi/6),y+ry*sin(a),z+rz*cos(a)*sin(k*pi/6)) for k in range(12)]
            low,high=row(j),row(j+1)
            for i in range(12):
                q.face([low[i-1],high[i-1],high[i],low[i]],colour)
            if j==0:q.face(low,colour)
            if j==5:q.face(reversed(high),colour)
    ginger="d47b31"
    shape(0,.197,.024,.177,.204,.135,ginger)
    shape(0,.172,-.081,.114,.156,.064,"fff1cf")
    shape(0,.41,-.037,.208,.167,.156,ginger)
    for k in (-1,1):
        q.cut([(k*.065,.513),(k*.195,.636),(k*.191,.432)],-.092,.097,ginger)
        q.cut([(k*.116,.524),(k*.171,.589),(k*.162,.502)],-.095,.012,"f6b09a")
        shape(k*.062,.082,-.102,.049,.084,.051,BONE)
        shape(k*.056,.353,-.169,.071,.054,.031,"fff1cf")
        q.stroke([(k*.056,.42,-.19),(k*.083,.438,-.19),(k*.108,.418,-.183)],.013,"4a3534")
        for v in range(2):
            q.rod((k*.084,.369-v*.018,-.195),(k*.214,.394-v*.048,-.17),.0042,"603f33",n=4)
    q.cut([(-.026,.38),(.026,.38),(0,.358)],-.208,.012,"9b4d40")
    for x in (-.054,0,.054):
        q.rod((x,.523,-.148),(x*.83,.475,-.181),.011,"a2582f",n=5)
    tail=book.part("JingsiTail",(-.114,.079,.046),parent=q)
    path=[(0,0,0),(-.144,.021,-.012),(-.229,.096,.016),(-.282,.174,.004),(-.251,.254,-.012)]
    for i,(a,b) in enumerate(zip(path,path[1:])):
        tail.rod(a,b,.034,("d47b31","ac5934","dc8139",BONE)[i],n=7,top=.032)


def dining_hall(book,s,p):
    w,z=s.w,-s.d/2
    book.block((0,0,0),w,s.d,5.276,parent=p)
    p.slab((0,2.478,.1),(w,4.956,s.d-.2),"ede1c5","Kraft","bba58b")
    p.slab((0,.213,.012),(w+.11,.426,s.d+.05),"9a7765")
    for x in (-10.51,-7.51,-4.52,-1.55,1.55,4.52,7.51,10.51):
        p.slab((x,2.478,z+.075),(.266,4.956,.387),"c1a286")
        p.slab((x,.397,z+.075),(.386,.721,.441),"927266")
    for j in range(-3,4):
        x=j*3
        glass(p,x,3.702,z+.064,2.477,1.51,4,j+9)
        p.slab((x,2.909,z-.016),(2.597,.119,.361),BONE)
        if j==0:continue
        glass(p,x,1.337,z+.036,2.549,1.722,4,j+1)
        p.slab((x,2.341,z-.262),(2.886,.092,1.015),MOSS)
        for i in range(6):
            p.slab((x+(i-2.5)*.458,2.259,z-.759),(.452,.164,.067),
                   "508568" if i%2 else "45765c")
    doorway(p,0,z-.056,2.63,.093,2.329)
    p.slab((0,2.481,z-.519),(4.95,.151,1.376),MOSS)
    p.slab((0,2.476,z-1.212),(4.95,.071,.031),BRASS)
    p.slab((0,.084,z-.519),(3.014,.106,1.306),SHADE)
    plate=book.part("Plate_FirstMeal",(0,2.671,z-1.185),parent=p)
    plate.slab((0,0,0),(4.731,.616,.107),"275d4d")
    p.local(rot=(0,180,0))
    for j in range(-5,6):
        for y in (1.39,3.64):
            glass(p,j*1.871,y,z-.05,1.387,1.123,3,j)
    for k in (-1,1):
        p.local(rot=(0,90*k,0))
        for j in (-1,0,1):
            for y in (1.424,3.749):
                glass(p,j*1.91,y,-w/2-.035,1.431,1.39,3,j)
    p.local()
    p.slab((0,4.922,0),(w+.42,.181,s.d+.462),BONE)
    for j in range(8):
        p.slab((0,5.061+.088*j,0),(w+.334-.173*j,.119,s.d+.371-.82*j),
               "ac473b" if j%2==0 else "b94c3e","Card","843728")
    p.slab((0,5.778,0),(w-1.13,.148,1.59),"924034")
    green_lane(book,s,p)


def stall(q,n):
    red=("ae3935","cb5345")
    white=("fff6df","e5dece")
    a,b=red if n in (1,3) else white
    for k in (-1,1):
        for m in (-1,1):
            q.rod((k*1.312,.074,m*.816),(k*1.312,2.117,m*.816),.031,"909996",n=6)
        q.slab((0,2.147,k*.917),(2.934,.188,.057),a)
        q.slab((k*1.434,2.147,0),(.064,.188,1.864),a)
    corners=[(-1.492,-.964),(1.492,-.964),(1.492,.964),(-1.492,.964)]
    for i,(x,z) in enumerate(corners):
        u,v=corners[i-1]
        q.panel([(u,2.226,v),(x,2.226,z),(x*.408,2.408,z*.408),(u*.408,2.408,v*.408)],
                (0,.032,0),a if i%2 else b)
        q.panel([(u*.408,2.408,v*.408),(x*.408,2.408,z*.408),(0,2.778,0)],
                (0,.032,0),a if i%2 else b)
    q.slab((0,.446,-.339),(2.326,.719,.791),("b54c35","2d6359","49848c","9e3538","497668")[n],"Kraft")
    q.slab((0,.831,-.339),(2.392,.08,.844),BONE)
    for j in range(6):
        x=(j-2.5)*.328
        if (n+j)%4==0:
            q.rod((x,.878,-.41),(x,1.032,-.41),.077,"b45a40",n=7,top=.111)
            for k in range(5):
                q.rod((x,1.033,-.41),(x+.091*cos(k*1.26),1.177+.033*(k%3),-.41+.09*sin(k*1.26)),
                      .051,("698e48","97ab47")[k%2],"Leaf",n=5,top=.015)
            continue
        for k in range(2+(j*5+n)%4):
            y=.887+.048*k
            q.slab((x+.013*sin(j+k),y,-.429),(.258,.041,.319),BONE)
            q.slab((x,y+.021,-.429),(.274,.012,.347),("a6423a","e1a449","397884","54754b","784763")[(k+j+n)%5])
            q.slab((x,y,-.597),(.271,.042,.012),("a6423a","e1a449","397884","54754b","784763")[(k+j+n)%5])
    # Pennants just under the front valance.
    for i in range(10):
        x=(i-4.5)*.265
        q.cut([(x-.114,2.063),(x+.114,2.063),(x,1.884)],-.935,.016,
              ("d4a74a","c6493b","508576","d7e2ca")[i%4])


def green_lane(book,s,p):
    z=-s.d/2
    q=book.part("GreenLeafLane",(0,0,z),parent=p)
    # Paving and staggered joints are drawn just above the main ground.
    q.slab((-11.64,.054,-4.676),(85.6,.033,9.242),"d7d2c7","Kraft")
    for i in range(14):
        t=-.18-i*.68
        q.slab((-11.64,.072,t),(85.55,.003,.016),"b8b4ad")
        for j in range(42):
            q.slab((-53.7+2.027*j+1.01*(i%2),.072,t-.336),(.013,.003,.659),"bebbb3")
    # A timber bench wraps each tree well. Reuse two crown meshes along the street.
    rng=Random(622)
    copies=[]
    points=[(-53,-6.71),(-47.19,-4.92),(-41.74,-4.92),(-36.36,-4.92),
            (-31.76,-5.04),(-26.42,-4.89),(-19.47,-4.87),(-13.56,-4.93),
            (-5.93,-7.98),(6.46,-5.19),(12.36,-5.18),(17.66,-5.189),
            (26.35,-5.371),(29.028,-5.246)]
    for i,(x,v) in enumerate(points):
        a=(x,0,v)
        if i<2:
            model=book.part("LeafShade"+str(i),a,parent=q)
            tree(model,0,0,rng,1.186+i*.11)
            copies.append(model)
        else:
            book.link(copies[i%2],"LeafShade"+str(i),a,(0,i*53%360,0),q)
        q.slab((x,.223,v),(1.713,.344,1.713),"7a422e","Kraft")
        q.slab((x,.402,v),(1.187,.017,1.202),"75543f")
        for j in range(3):
            for k in (-1,1):
                r=.602+j*.12
                q.slab((x+k*r,.425,v),(.114,.073,1.814),WOOD,"Kraft","763e30")
                q.slab((x,.425,v+k*r),(1.091,.073,.114),WOOD,"Kraft","763e30")
        book.block((x,0,z+v),1.818,1.814,.503,parent=p)
        book.block((x,0,z+v),.368,.38,2.963,parent=p)
    for i,x in enumerate((-46,-42.9,-39.8,-24,-20.9)):
        a=book.part("LeafBooth"+str(i),(x,0,-7.937),(0,180,0),parent=q)
        stall(a,i)
        book.block((x,0,z-7.937),2.73,1.701,2.247,parent=p)
    for x in (-49.19,-33.96,-16.81,9.52,27.66):
        q.rod((x,.067,-5.13),(x,3.502,-5.13),.054,IRON,n=8)
        q.rod((x,3.497,-5.13),(x,3.719,-5.13),.13,"fff1ba","Window",n=8,top=.267)
        q.rod((x,3.719,-5.13),(x,3.826,-5.13),.335,IRON,n=8,top=.068)
        book.block((x,0,z-5.13),.122,.123,3.53,parent=p)
    sign=book.part("GreenLeafSign",(13.379,0,-7.174),(0,180,0),parent=q)
    for side in (-1,1):
        sign.slab((side*.985,.988,0),(.112,1.865,.119),IRON)
    sign.slab((0,1.56,0),(2.122,.857,.133),MOSS,"Card",IRON)
    sign.slab((0,1.189,-.076),(1.965,.017,.012),BRASS)
    book.block((13.379,0,z-7.174),2.122,.146,1.989,parent=p)

