"""Editable SUFE Halls and Gardens. Run in Atelier with Blender Python and Shapely 2.1+."""
from math import sin, cos, pi, tau
from random import Random
import shapely as sh
from campus_ground import substrate
from campus_plan import Plan
from sufe_plan import EXPANSION, WEST_ENTRY
from sufe_passage import west, gallery
from sufe_perimeter import runs, fence
from sufe_colleges import faculty, residence
from sufe_dorm27 import dorm27
from sufe_twenty import tower
from sufe_lanes import jingsi, dining_hall
from sufe_teaching import classroom, covered_link
from sufe_guoding import guoding, theatre
from sufe_wuchuan import workshop, sawtooth
from sufe_yingxian import yingxian
from craft import Book, CREAM, CORE, NAVY, GOLD, Y, tint

BRICK, CLAY, DARK = "a93236", "d95739", "733338"
COOL, GLASS, SUN = "26756f", "366075", "ffbf4b"


def label(book, parent, site, y, z):
    w = max(2.9, min(site.w*.87, len(site.title)*.49+.6))
    board = book.part("Plate_"+site.id, (0,y,z),parent=parent)
    board.slab((0,0,0),(w,.72,.105),BRICK,"Book",DARK)
    for side in [-1,1]:
        board.slab((0,.337*side,-.063),(w,.037,.031),GOLD)


IVORY, RECESS, TILE = "f3e6cf", "d6c5ab", "b63b31"


def eave(p, x, y, z, width, depth, rise, rows=5):
    """Fold a stepped strip around the wall. y is the underside of the eave."""
    p.slab((x,y+.046,z),(width+.035,.092,depth+.035),IVORY,"Card",RECESS)
    p.slab((x,y-.014,z), (width-.02,.028,depth-.08),"8e5b49")
    for i in range(rows):
        dy=rise/rows
        p.slab((x,y+.092+(i+.5)*dy,z),(width-i*.024,dy,depth-i*dy*.54),
               "da6642","Kraft",TILE if i%2 else "c44332")


def gate(book,s,p):
    if s.id=="Guoding":
        guoding(book,s,p)
        return
    w=s.w
    for i in [-1,1]:
        x=i*(w*.5-.57)
        book.block((x,0,0),1.06,1.32,4.8,parent=p)
        p.slab((x,2.25,0),(1.06,4.5,1.32),BRICK,"Kraft",DARK)
        for h in [.27,3.77,4.45]:
            p.slab((x,h,0),(1.26,.18,1.54),CREAM)
        p.slab((x,2.05,-.675),(.48,2.91,.03),"eeba64")
        for j in range(6):
            p.slab((x,1+j*.38,-.704),(.26,.12,.02),DARK)
        p.disc((x,4.74,0),.41,.22,SUN,n=6)
    p.slab((0,4,0),(w-.8,1.04,.76),DARK,"Kraft",BRICK)
    p.slab((0,4.63,0),(w+.7,.23,1.77),BRICK,"Kraft",CLAY)
    p.slab((0,4.79,0),(w+.26,.12,1.42),CLAY)
    label(book,p,s,4,-.47)



def ribbon(p, z, y, width, height, bays):
    """Glazed strip with dark transoms and a repeating deep mullion."""
    p.slab((0,y,z),(width,height,.11),"536e79","Window")
    for j in range(bays+1):
        x=width*(j/bays-.5)
        p.slab((x,y,z-.085),(.054 if j%4 else .09,height,.093),"403a35")
    for f in (-.49,.243,.49):
        p.slab((0,y+f*height,z-.082),(width,.055,.069),"393736")


def yuheng(book,s,p):
    w,d=s.w,s.d
    z=-d/2
    # Recess the entrance behind the columns, keeping the steps within
    # the approach and the wings inside the site's original walk bounds.
    # The compressed plot needs a broad silhouette; keep the name visible
    # below the third-person toolbar when the player reaches the steps.
    rise=.942
    p.local(scale=(1,rise,1))
    book.block((0,0,0),w,d,6.55*rise,parent=p)
    p.slab((0,3.23,.57),(w,6.46,d-1.14),IVORY,"Card","d6c9b5")
    for i in range(3):
        p.slab((0,.055+.092*i,z+.27),(w*.72-i*.1,.109,1.99-i*.29),"b4583c","Kraft","994131")
    ribbon(p,z+1.08,1.29,w*.81,2.06,14)
    for sign in (-1,1):
        p.slab((sign*.499,1.267,z+.89),(.976,2,.094),"304945","Window")
        p.slab((sign*.123,1.21,z+.818),(.042,.39,.06),"e0af6b")
        for f in (.125,.322):
            x=sign*w*f
            p.slab((x,1.29,z+.047),(.368,2.31,.475),"853d30","Kraft","693327")
            p.slab((x,.335,z+.047),(.434,.189,.532),"60312a")
            if f==.125:
                p.slab((x,1.4,z-.205),(.139,.985,.047),"da984e")
        # Recesses between twin low wings and the central upper deck.
        x=sign*w*.44
        p.slab((x,2.8,z+.61),(w*.12,5.6,1.24),IVORY,"Card",RECESS)
        for y in (1.52,3.44,5.13):
            p.slab((x,y,z-.037),(w*.117,1.09,.096),GLASS,"Window")
            for dx in (-.335,0,.335):
                p.slab((x+dx,y,z-.096),(.051,1.16,.071),"44382e")
            p.slab((x,y+.263,z-.093),(w*.117,.049,.064),"44382e")
        eave(p,x,5.7,z+.71,w*.134,2.1,.55)
        for floor in range(3):
            for j in range(8):
                zz=z+1.99+j*1.31
                p.slab((sign*w*.5,1.34+floor*2,zz),(.11,1.27,1.16),GLASS,"Window")
    eave(p,0,2.36,z+.324,w*.81,1.99,.57)
    ribbon(p,z+1.04,3.387,w*.804,.962,20)
    ribbon(p,z+1.04,5.48,w*.94,1.46,24)
    p.slab((0,4.318,z+1.019),(w,.831,.287),IVORY,"Card",RECESS)
    plate=book.part("Plate_"+s.id,(0,4.318*rise,z+.856),parent=p)
    plate.slab((0,0,0),(3.43,.815*rise,.053),IVORY)
    eave(p,0,6.41,.43,w+.27,d-.48,.65)
    p.slab((0,7.63,1.329),(w*.69,1.31,d*.65),IVORY,"Kraft",RECESS)
    for i in range(3):
        p.slab((2.05+i*.46,7.77,1.309-d*.325),(.35,.256,.065),"426272","Window")
    eave(p,0,8.22,1.329,w*.704,d*.67,.56)
    p.slab((1.774,9.038,.55),(2.26,1.05,3.39),"dbc5aa")
    eave(p,1.774,9.51,.55,2.54,3.65,.38,4)


def red_hall(book,s,p):
    # The low base and deep brown window reveals distinguish this side of the lawn.
    w,d=s.w,s.d
    h=s.floors*1.386
    book.block((0,0,0),w,d,h,parent=p)
    p.slab((0,h/2,0),(w-.6,h,d-.6),"b66544","Kraft","995138")
    p.slab((0,1.27,0),(w,2.54,d),"99523a","Kraft","743c31")
    eave(p,0,2.54,0,w+.23,d+.27,.35,3)
    for r in range(4):
        span,depth=(w,d) if r%2==0 else (d,w)
        n=11 if r%2==0 else 4
        p.local((0,0,0),(0,90*r,0))
        for j in range(n):
            x=(j-(n-1)/2)*(span-.79)/n
            for k in range(2,s.floors):
                y=(k+.56)*1.386
                z=.29-depth/2
                p.slab((x,y,z),(.734,.721,.07),"394552","Window")
                p.slab((x,y-.015,z-.042),(.593,.56,.042),"64818a","Window")
                p.slab((x,y,z-.072),(.049,.647,.034),"443831")
                p.slab((x,y-.359,z-.059),(.79,.054,.128),IVORY)
            if r!=0 or abs(x)>1.5:
                p.slab((x,1.605,-depth/2),(.812,1.243,.104),"344852","Window")
    p.local()
    p.slab((0,1.29,-d/2),(1.86,2.58,.158),"304650","Window")
    p.slab((0,1.29,-d/2-.099),(.069,2.58,.078),IVORY)
    eave(p,0,h-.037,0,w-.282,d-.145,.69)
    p.slab((-.492,h+.879,0),(w*.35,.643,d*.63),DARK)
    label(book,p,s,2.165,-d/2-.139)



def facade(book,s,p):
    if s.id in ("First","Second"):
        return classroom(book,s,p)
    if s.id=="FirstMeal":
        return dining_hall(book,s,p)
    if s.form=="dorm":
        if s.id in ("Dorm12","Dorm13","Dorm14","Dorm15","Dorm16","Dorm17"):
            return jingsi(book,s,p)
        if s.id=="NorthLane":
            return tower(book,s,p)
        if s.id=="Dorm27":
            return dorm27(book,s,p)
        return residence(book,s,p,label)
    if s.id in ("InfoMgmt","Computing","SouthHall","DataScience","Stats"):
        return faculty(book,s,p)
    if s.id=="Arts":
        return theatre(book,s,p)
    if s.id=="Library":
        return yingxian(book,s,p)
    if s.id=="Shuttle":
        return workshop(book,s,p)
    if s.id=="Stadium":
        return sawtooth(book,s,p)
    if s.id=="Yuheng":
        return yuheng(book,s,p)
    if s.id=="Red":
        return red_hall(book,s,p)
    w,d=s.w,s.d
    h=s.floors*1.52+1.27
    book.block((0,0,0),w,d,h+.3,parent=p)
    p.slab((0,.28,0),(w,.56,d),"b99076","Kraft")
    if s.form=="works":
        p.slab((0,h*.39,0),(w-.3,h*.78,d-.3),"588984","Kraft")
        for i in range(5):
            y=.45+i*h*.19
            p.slab((0,y,0),(w,.15,d),CORE)
        for i in range(13):
            for side in [-1,1]:
                p.slab(((w-.6)*(i/12-.5),h*.44,side*d*.5),(.112,h*.88,.13),CREAM)
        p.slab((0,.826,0),(w+.17,1.65,d+.14),"326467")
        p.slab((0,1.67,0),(w+.18,.11,d+.18),SUN)
        p.slab((-w*.31,h,0),(.42,h,.42),SUN)
        p.slab((0,h*1.47,0),(w,.26,.29),SUN)
        label(book,p,s,.99,-d*.5-.19)
        return
    stone = "efc48a" if s.form in ("arts","red") else "f3dfb7"
    p.slab((0,h*.5+.21,0),(w-.18,h-.42,d-.18),stone,"Card")
    for side in [-1,1]:
        for cross in [False, True]:
            span,length=(d,w) if cross else (w,d)
            p.local((0,0,0),(0,(90 if cross else 0)+(180 if side>0 else 0),0))
            z=-length/2
            count=max(2,int(span/1.48))
            cell=(span-.55)/count
            for f in range(s.floors):
                y=1.36+1.52*f
                p.slab((0,y,z+.042),(span-.51,.95,.09),GLASS if f%2 else "4c7886","Window")
                p.slab((0,y-.53,z),(span-.29,.12,.24),CREAM)
                for i in range(count+1):
                    p.slab(((i-count*.5)*cell,y,z-.045),(.14,1.05,.15),stone)
                if s.form=="class" and f%2==0:
                    p.slab((0,y+.5,z),(span,.137,.24),BRICK)
            if s.form=="arts":
                for i in range(count+1):
                    p.slab(((i-count*.5)*cell,h*.5,z-.15),(.19,h,.24),CREAM)
    p.local()
    p.slab((0,h,0),(w+.36,.32,d+.37),CREAM,"Card",CORE)
    if s.form=="gym":
        for i in range(10):
            x=(i/10-.5)*w
            p.slab((x+w*.05,h+.31,0),(.103*w,.35+sin((i+.5)*pi/10)*1.75,d+.28),
                   "64a7ac" if i%2 else "499698","Card","32737e")
    else:
        dye = COOL if s.form=="food" else CLAY if s.form=="red" else "bf5444"
        for i in range(4):
            p.slab((0,h+.24+i*.156,0),(w+.43-i*.47,.18,d+.47-i*.58),dye,"Kraft",tint(dye,.26))
        if s.form=="class":
            p.slab((w*.23,h+.97,0),(w*.24,.44,d*.31),CREAM)
    p.slab((0,1.06,-d*.5-.055),(2.04,2.12,.21),NAVY)
    for i in [-1,1]:
        p.slab((i*.43,1.08,-d*.5-.186),(.769,1.78,.053),"70a3a2","Window")
        p.slab((i*1.1,1.2,-d*.5-.37),(.23,2.4,.48),CREAM)
    p.slab((0,2.4,-d*.5-.49),(3.58,.18,1.17),CREAM,"Card",CORE)
    label(book,p,s,2.87,-d*.5-.44)
    if s.form=="food":
        for i in range(11):
            p.slab(((i-5)*.34,2.264,-d*.5-.837),(.34,.25,1.36),CLAY if i%2 else CREAM)


def sport(p,s):
    w,d=s.w,s.d
    if s.form=="field":
        r=w*.5
        half=(d-w)*.5
        for i in range(7):
            a=r-i*.45
            path=[(a*cos(j*pi/20),sign*half+a*sign*sin(j*pi/20)) for sign in (1,-1)
                  for j in (range(21) if sign==1 else range(20,-1,-1))]
            p.flat(path,.052+.012*i,.011,"ce644a" if i!=6 else "66ab77")
            if i<6:
                p.stroke([(x,.067+.012*i,z) for x,z in path+[path[0]]],.049,CREAM)
        for i in range(9):
            p.slab(((i-4)*1.44,.137,0),(1.44,.013,21.5),"71ab65" if i%2 else "8dbc68")
        p.ring((0,.154,0),2.6,.08,.013,CREAM,n=36)
        for z in (0,10.7,-10.7):
            p.slab((0,.154,z),(13.1,.014,.09),CREAM)
        for side in [-1,1]:
            p.slab((6.49*side,.154,0),(.09,.014,21.48),CREAM)
            p.stroke([(-2,.16,10.7*side),(-2,1.48,10.7*side),(2,1.48,10.7*side),(2,.16,10.7*side)],.11,CREAM)
    else:
        p.slab((0,.055,0),(w,.07,d),"258c86")
        for i in [-1,0,1]:
            p.slab((0,.095,(d/2-.33)*i),(w-.63,.018,.078),CREAM)
            p.slab(((w/2-.33)*i,.095,0),(.078,.018,d-.6),CREAM)
        p.slab((0,.44,0),(w-.32,.69,.046),NAVY)
        p.slab((0,.8,0),(w-.22,.07,.06),CREAM)


def guoding_street(book, plan):
    # Work in the street's frame, not the slightly skewed angle of the gate.
    gate=plan.sites["Guoding"]
    road=max(sh.get_parts(plan.ways["street"]), key=lambda area:area.centroid.x)
    cx=road.centroid.x
    p=book.part("GuodingCrossing",(cx,0,gate.z),(0,270,0))
    # Stop the street center line before the yellow grid and crosswalk.
    p.slab((2,.046,0),(11.36,.012,5.5),"778594","Kraft")
    for s in (-1,1):
        p.slab((s*3.5,.061,0),(.073,.011,5.34),"eab445")
        p.slab((0,.061,s*2.64),(7.06,.011,.073),"eab445")
        for i in range(-4,5):
            k=i*1.4
            lo,hi=max(-2.64,-3.5-k),min(2.64,3.5-k)
            p.beam((s*(lo+k),.059+.002*s,lo),(s*(hi+k),.059+.002*s,hi),
                   .06,"f0b84b",depth=.006,normal=(0,1,0))
    for i in range(11):
        p.slab((5.71,.061,2.58-.515*i),(3.28,.014,.267),CREAM)
    for x in [-4.7,-3.54,3.51,4.65,5.8,6.95,8.10,9.25,10.4]:
        p.disc((x,.103,3.82),.155,.113,"b6a58e",n=10)
        for i in range(8):
            a,b=sin(i*pi/8),sin((i+1)*pi/8)
            h=.292-.214*cos(i*pi/8)
            k=.292-.214*cos((i+1)*pi/8)
            p.rod((x,h,3.82),(x,k,3.82),.21*max(.01,a),"c5baa4",n=16,top=.21*max(.01,b))
    # Pedestrian signal beside the crossing. The center and both side passages stay clear.
    for x in (9.516,-6.834):
        p.rod((x,0,3.51),(x,2.63,3.51),.046,"536065",n=7)
        p.slab((x,2.43,3.46),(.392,.74,.22),"262f34")
        for y,c in [(2.58,"682f2a"),(2.26,"6dfaa0")]:
            p.oval((x,y,3.34),.126,.126,.05,"111c21",n=14)
            p.oval((x,y+.073,3.328),.021,.021,.018,c,n=9)
            p.slab((x,y+.006,3.322),(.034,.079,.011),c)
            for side in (-1,1):
                stretch=.058 if y<2.5 else .024
                p.beam((x,y-.018,3.322),(x+side*stretch,y-.091,3.322),.021,c)
                p.beam((x,y+.039,3.322),(x+side*stretch,y-.013,3.322),.017,c)
            p.slab((x,y+.139,3.306),(.346,.034,.22),"202b31")


def fountain(book,plan):
    water=plan.pools["Mirror"]
    rx,rz=(water.bounds[i+2]-water.bounds[i] for i in range(2))
    p=book.part("MirrorFountain",(water.centroid.x,0,water.centroid.y))
    p.ring((0,.16,0),rx/2+.10,.214,.265,"dfd1b5","Card",n=28,ratio=rz/rx,edge="b39e80")
    for j in range(5):
        p.slab((0,.078+j*.276,0),(1.12,.27,1.12),
               "cbbca5","Kraft","aca598" if j%2 else "bdb3a2")
    for i in range(4):
        p.local((0,-.152,0),(0,90*i,0))
        p.slab((0,1.37,-.635),(.518,.412,.613),"b6a692","Kraft")
        p.slab((0,1.733,-.872),(.584,.434,.407),"d2c4ae","Kraft","b4a48f")
        p.slab((0,1.669,-.482),(.27,.10,.481),"938675","Kraft")
        p.slab((0,1.87,-.207),(.439,.31,.415),"cabbad","Kraft")
    p.local()
    # Small fan jets rather than a solid dome over the sculpture.
    for i in range(12):
        a=i*tau/12
        x,z=rx*.368*cos(a),rz*.365*sin(a)
        p.disc((x,-.017,z),.081,.103,"718c8a",n=8)
        for j in range(3):
            b=a+j*tau/3
            p.stroke([(x+.36*cos(b)*t,1.14*t*(1-t)-.035*t,z+.36*sin(b)*t)
                      for t in (0,.25,.5,.75,1)],.018,"f5ffff","Frost")
        p.ring((x,-.02,z),.331,.026,.008,"d8fff0",n=12)


def green_axis(book,plan):
    p=book.part("YuhengGarden")
    for i in (-1,1):
        # Leave a gap at the paths towards Arts and the first teaching building.
        for j in range(21):
            x=120.67+j*.387
            z=17.64-(x-120.42)*.035+4.29*i
            x,z=x*EXPANSION,z*EXPANSION
            if plan.pavement.distance(sh.Point(x,z))<.39:continue
            p.slab((x,.239,z),(.435*EXPANSION,.387,.51),
                   "90b34f" if j%2 else "88a94b","Leaf","538248")
            # A low border of flower heads marks the lawn, away from the walking line.
            for sign in (-1,1):
                p.disc((x+.093*sign,.456,z+.088*sign),.091,.053,
                       ("f4c343","f7ead1","d55936")[j%3],"Leaf",n=6)
        for j in range(4):
            x,z=110.17+i*.24,17.85+i*(3.18+j*.966)
            x,z=x*EXPANSION,z*EXPANSION
            if plan.pavement.distance(sh.Point(x,z))<.46:continue
            p.rod((x,.03,z),(x,.55,z),.342,"497142","Leaf",n=9,top=.56)
            p.rod((x,.55,z),(x,.93,z),.56,"699742","Leaf",n=9,top=.455)
            p.rod((x,.93,z),(x,1.1,z),.455,"8db24b","Leaf",n=9,top=.216)
        for x,z,k in [(110.65,17.76+5.12*i,1.05),(119.1,17.58+6.05*i,.85),
                      (126.1,17.32+5.15*i,.89)]:
            x,z=x*EXPANSION,z*EXPANSION
            if plan.pavement.distance(sh.Point(x,z))<.55:continue
            p.local((x,0,z),(0,i*15,0),(k,k,k))
            p.rod((0,0,0),(0,5.64,0),.174,"7a5136","Kraft",n=7,top=.061)
            for tier in range(6):
                y=1.29+tier*.774
                r=1.67-.189*tier
                c=("24543c","2b6542","427850")[tier//2]
                p.rod((0,y,0),(0,y+1.39,0),r*.884,c,"Leaf",n=8,top=.045)
                # Break up the cone silhouettes with drooping, staggered branches.
                for j in range(8):
                    a=(j+tier*.41)*tau/8
                    tip=r*(.91+.18*sin(j*3+tier))
                    p.blade((0,y+.81,0),(tip*cos(a),y-.219,tip*sin(a)),
                            (-r*.23*sin(a),0,r*.23*cos(a)),
                            (0,.234,0),tint(c,.042*(j%3)),"Leaf")
            p.local()


def welcome_tent(p):
    for x in (-1.18,1.18):
        for z in (-.59,.59):
            p.slab((x,1.01,z),(.063,2.02,.063),IVORY)
    p.slab((0,1.96,0),(2.66,.238,1.54),BRICK)
    for y,w,d in [(2.128,2.63,1.52),(2.238,2.01,1.165),(2.348,1.403,.81),(2.458,.79,.459)]:
        p.slab((0,y,0),(w,.118,d),"dc473a","Kraft","ca382d")
    p.slab((0,.439,.16),(2.11,.863,.61),BRICK,"Kraft",DARK)
    p.slab((0,.89,.16),(2.19,.071,.68),CREAM)
    for j in range(3):
        p.slab((.58,.948+j*.045,.13),(.5,.043,.31),IVORY,"Card",COOL)
    for x,c,h in [(-.883,"e98c3a",.67),(-.408,"367981",.54)]:
        p.slab((x,h/2+.08,-.39),(.41,h,.25),c)
        for q in (-1,1):
            p.slab((x+.081*q,h+.18,-.39),(.026,.23,.033),NAVY)
            p.disc((x+.109*q,.076,-.39),.041,.081,NAVY,n=6)
        p.slab((x,h+.31,-.39),(.21,.041,.055),NAVY)



def grounds(plan):
    book=Book("SufeGardens")
    substrate(book,plan)
    guoding_street(book,plan)
    fountain(book,plan)
    green_axis(book,plan)
    for s in plan.sites.values():
        if s.form in ("field","court"):
            sport(book.part(s.id,(s.x,0,s.z),(0,s.angle,0)),s)
        if s.id in ("Welcome","EastGate","GradGate","Baggage"):
            p=book.part(s.id,(s.x,0,s.z+.99))
            if s.id=="EastGate":
                welcome_tent(p)
                continue
            for i in [-1,1]:
                p.slab((i*1.16,1.03,0),(.08,2.06,.09),CREAM)
            p.slab((0,.51,.18),(2.34,1.02,.69),BRICK)
            p.slab((0,2.15,0),(2.85,.18,1.43),CLAY)
            p.cut([(-1.42,2.18),(0,2.73),(1.42,2.18)],-.72,1.44,BRICK)
    rng=Random(1917)
    # Keep the approaches, parked bikes and both sides of the shared court visible.
    def plot(a,b,c,d):
        return sh.box(a*EXPANSION,b*EXPANSION,c*EXPANSION,d*EXPANSION)
    safe=plan.available.buffer(-.45) - plot(136,7,150,28)
    clear=plot(104,9,138,25).union(sh.box(201,38,242,68))
    for key in ("Library","Stadium","Shuttle","Red"):
        site=plan.sites[key]
        span=site.w*.52
        clear=clear.union(sh.Polygon([site.world(x,-site.d/2-depth)
            for x,depth in [(-span,0),(span,0),(span,12),(-span,12)]]))
    # Preserve the sightline to the glazed stair end.
    lib=plan.sites["Library"]
    clear=clear.union(sh.Polygon([lib.world(x,z-lib.d/2) for x,z in
          [(-27,-8),(-10,-8),(-10,12),(-27,12)]]))
    arts=plan.sites["Arts"]
    clear=clear.union(sh.Polygon([arts.world(x,z-arts.d/2) for x,z in
        [(-9,-.1),(10,-.1),(14,-14),(-8,-14)]]))
    # Keep trunks away from masonry, doorsteps and the four college portraits.
    clear=clear.union(sh.union_all([sh.LineString([a,b]) for a,b,_ in runs(plan)]).buffer(.74))
    for key in ("InfoMgmt","Computing","SouthHall","DataScience","Stats","Dorm27","Dorm23","Dorm01","Guoding","WudongWest"):
        site=plan.sites[key]
        span=max(site.w*.52,9)
        if key=="Guoding": span=33
        clear=clear.union(sh.Polygon([site.world(x,-site.d/2-depth)
              for x,depth in [(-span,-1),(span,-1),(span,14),(-span,14)]]))
        if key in ("InfoMgmt","Computing","SouthHall"):
            clear=clear.union(sh.Polygon([site.world(x,site.d/2+depth)
                for x,depth in [(-span,-1),(span,-1),(span,8),(-span,8)]]))
    # The Wuchuan underpass canopy shares the paved apron of residence 27.
    highrise=plan.sites["Dorm27"]
    clear=clear.union(sh.Polygon([highrise.world(x,z-highrise.d/2) for x,z in
              [(9,-8),(22,-8),(22,12),(9,12)]]))
    # The ceremony is viewed from the open grass south of residence 20.
    twenty=plan.sites["NorthLane"]
    clear=clear.union(sh.Polygon([twenty.world(x,z-twenty.d/2) for x,z in
              [(-17,1),(21,1),(23,-34),(-17,-34)]]))
    clear=clear.union(sh.Point(*WEST_ENTRY).buffer(11.8))
    for name,bounds in (("Dorm12",(-11,31,-8,33)),("FirstMeal",(-56,31,-11,1))):
        site=plan.sites[name]
        x0,x1,z0,z1=bounds
        clear=clear.union(sh.Polygon([site.world(x,z-site.d/2)
            for x,z in [(x0,z0),(x0,z1),(x1,z1),(x1,z0)]]))
    sh.prepare(clear)
    sh.prepare(safe)
    trees={}
    for _ in range(6700):
        x,z=rng.uniform(-160,157)*EXPANSION,rng.uniform(-88,71)*EXPANSION
        if not sh.contains_xy(safe,x,z) or any((x-a)**2+(z-b)**2<10.2 for a,b in trees):
            continue
        trees[x,z]=rng.uniform(.67,1.28)
    print(len(trees),"trees")
    for i,((x,z),k) in enumerate(trees.items()):
        if i%60==0: p=book.part("Canopy%02d"%(i//60))
        # Skip the hand-planted corridor after consuming the same random
        # draws to avoid re-coloring unrelated trees when pruning the list.
        p.local((x,.032,z),(0,rng.random()*60,0),(k,k,k))
        c=rng.choice(["609859","438a68","78ac66","e2923c","eabb39","eb9330","79a361","4d9060"])
        leaves=[(rng.uniform(-1,1),.018,rng.uniform(-1,1)) for _ in range(3)]
        if sh.contains_xy(clear,x,z):continue
        p.rod((0,0,0),(0,2.41,0),.149,"8d5433","Kraft",n=5,top=.086)
        for a,y,b,r in [(0,1.45,0,.47),(0,2.56,0,1.26),(.09,3.24,0,.91),(0,4.29,0,.12)]:
            if y>1.5: p.rod(prev,(a,y,b),rr,tint(c,.08*(y-2)),"Leaf",n=7,top=r)
            prev,rr=(a,y,b),r
        for leaf in leaves:
            p.disc(leaf,.165,.008,"ffcc5e",n=5,depth=.078)
    book.save()


if __name__=="__main__":
    plan=Plan("Sufe")
    halls=Book("SufeHalls")
    for site in plan.sites.values():
        if site.floors or site.form=="gate":
            root=halls.part(site.id,(site.x,0,site.z),(0,site.angle,0))
            (facade if site.floors else gate)(halls,site,root)
        if site.id=="Sanmen":
            sign=halls.part("Sanmen",(site.x+3.32,0,site.z))
            sign.slab((0,1.17,0),(.12,2.34,.12),DARK)
            label(halls,sign,site,2.36,-.06)
    covered_link(halls,plan)
    west(halls)
    gallery(halls)
    fence(halls,plan)
    halls.save()
    grounds(plan)
