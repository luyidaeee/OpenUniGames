"""Guoding Road: tiled gate and the former auditorium. Local -z is the street."""
from random import Random
from math import cos, sin, tau
from craft import CREAM, tint
from sufe_plan import GUODING_WALLS
from sufe_yingxian import crown, ink

PLASTER="fff8e9"
SHADOW="c3b6a3"
IRON="37454a"
RIB="823127"
BRONZE="a38555"


def tile(p,x,y,z,w,d,rise,rows=6,step=.108):
    """Fold the street and campus slopes around a flat crown. Draw the tile joints
    on the slopes, not on the fascia, so the rows recede in an oblique view."""
    p.slab((x,y,z),(w,.093,d),"ded1b9","Card","998274")
    p.slab((x,y+.053,z),(w+.031,.035,d+.018),RIB)
    n=max(3,round(w/step))
    run=min(d*.343,rise*.407)
    top=y+.068+rise
    for side in (-1,1):
        def pt(a,b,offset=0):
            return (x+a*(w-.086*b),y+.068+rise*b,z+side*(d*.5-run*b+offset))
        for j in range(rows):
            a,b=j/rows,(j+1)/rows
            color=("b33a2e","bf4332","b83e2d","c34c36")[j%4]
            p.face([pt(-.5,a,.019),pt(.5,a,.019),pt(.5,b),pt(-.5,b)],color,"Kraft")
            p.face([pt(-.5,a),pt(.5,a),pt(.5,a,.019),pt(-.5,a,.019)],"6e251e")
            p.face([pt(-.5,a,.021),pt(.5,a,.021),pt(.5,a+.021,.02),pt(-.5,a+.021,.02)],RIB)
        for i in range(1,n):
            a=i/n-.5
            p.face([pt(a,0,.022),pt(a,1,.022),pt(a+.009/w,1,.022),pt(a+.009/w,0,.022)],"8b2d23")
        a=x+side*w/2
        b=a-side*.043
        p.face([(a,y+.059,z-d*.5),(a,y+.059,z+d*.5),
                (b,top,z+d*.5-run),(b,top,z-d*.5+run)],RIB)
    p.slab((x,top,z),(w-.057,.045,d-2*run+.024),"af402f","Kraft","902e22")


def medallion(p,x,y,z,r):
    # A small open-book relief, not a reproduction of the seal.
    p.oval((x,y,z),r,r,.026,BRONZE,n=28)
    p.oval((x,y,z-.008),r*.906,r*.906,.012,"ece0c6",n=28)
    for side in (-1,1):
        p.cut([(x,y-.32*r),(x+.586*side*r,y-.209*r),(x+.586*side*r,y+.394*r),
               (x,y+.197*r)],z-.024,.023,BRONZE)
    for i in range(13):
        a=i*tau/13
        p.oval((x+.778*r*cos(a),y+.778*r*sin(a),z-.021),.029*r,.029*r,.014,BRONZE,n=5)


def hedge(p,rng,x,z,width,base=.13,height=.426):
    p.slab((x,base+height*.44,z),(width,.868*height,.473),"446737","Leaf")
    count=max(2,round(width/.301))
    for j in range(count):
        a=x+width*((j+.5)/count-.5)
        crown(p,a,base+height*.81,z,.237,rng.choice(("678441","799548","567d44")),rng)


def guoding(book,s,p):
    rng=Random(777)
    for x,w,d,h in GUODING_WALLS:
        book.block((x,0,0),w,d,h,parent=p)
        p.slab((x,h/2,0),(w,h,d),PLASTER,"Card","e1d8cb")
        p.slab((x,.128,0),(w+.025,.237,d+.043),"aaa093","Kraft")
        p.slab((x,.255,0),(w+.029,.028,d+.052),"dacbb6")
        for j in range(1,round(h/.59)):
            ink(p,x,j*.59,-d/2-.005,w,.011,"dbd3c5")
        if w<1:
            tile(p,x,h,0,w+.041,d+.051,.481,5)
            for sign in (-1,1):
                p.slab((x+sign*(w*.5-.018),h*.5,-d*.5),(.034,h,.044),"e2d9c9")
        else:
            tile(p,x,h,0,w+.047,d+.438,.489,5)
    # Broad central span. A gridded soffit is visible from the player path.
    p.slab((0,3.407,0),(6.47,.171,1.71),PLASTER,"Card",SHADOW)
    tile(p,0,3.504,0,6.484,1.865,.647,7)
    for i in range(-5,6):
        p.slab((i*.596,3.246,0),(.086,.163,1.76),"eee7d8","Card","d5c7b2")
    for j in (-1,0,1):
        p.slab((0,3.239,j*.831),(6.433,.162,.108),PLASTER,"Card","e3d7c7")
    for i in (-2.086,-.893,.893,2.086):
        p.disc((i,3.316,-.429),.088,.025,IRON,n=10)
        p.disc((i,3.291,-.429),.071,.021,"f8e6b6","Lamplight",n=10)
    for side in (-1,1):
        x=side*4.82
        p.slab((x,2.956,0),(1.902,1.016,.69),PLASTER,"Card",SHADOW)
        tile(p,x,3.441,0,1.924,.946,.451,5)
        tile(p,x,2.427,-.316,2.009,1.393,.311,4)
        for v in (-.675,.675):
            p.slab((x+v,2.349,-.586),(.071,.112,.71),"dbd2bc")
        # Notice and address plates, drainpipe and pedestrian luminaires.
        sign=side*3.55
        ink(p,sign,1.251,-.831,.51,.413,"e0b546" if side<0 else "2185a1")
        ink(p,sign,1.324,-.838,.49,.228,"efe4ca")
        for k in range(3):
            ink(p,sign,1.382-k*.069,-.846,.271 if k==0 else .359,.021,"b86a53")
        p.slab((x+.483,2.261,-.839),(.078,.246,.062),IRON)
        p.slab((x+.483,2.138,-.872),(.129,.079,.221),"c3c4be")
        p.slab((x+.483,2.134,-.996),(.087,.041,.042),IRON)
        p.rod((sign-.201,.14,.835),(sign-.201,3.16,.835),.034,"b4aa9c",n=8)
        # Rails and bollards flank, but never cross, the three clear openings.
        for i in range(11):
            a=side*3.066
            z=-2.985+i*.205
            p.rod((a,.102,z),(a,.688,z),.018,"b2bcbf",n=6)
        for y in (.161,.652,.713):
            p.slab((a,y,-1.966),(.048,.042,2.14),"d8dad4")
        for z in (-2.988,-.937):
            p.slab((a,.402,z),(.069,.736,.069),IRON)
            p.slab((a,.087,z),(.295,.104,.229),IRON)
            p.disc((a,.805,z),.062,.093,"e6c15b",n=8)
    # North name wall and low wing. The southern screen ends before the luggage route.
    wall=book.part("Plate_"+s.id,(6.78,1.949,-.396),parent=p)
    wall.slab((0,0,0),(1.881,2.878,.027),PLASTER)
    medallion(p,9.866,1.756,-.337,.374)
    sub=book.part("GuodingEnglish",(9.866,1.121,-.327),parent=p)
    sub.slab((0,0,0),(4.02,.233,.021),PLASTER)
    for a,b in ((8.521,1.711),(11.213,1.711)):
        ink(p,a,b,-.355,1.41,.018,BRONZE)
    for x,w in ((8.799,6.424),(-7.491,2.775)):
        p.slab((x,.149,-.68),(w,.228,.665),"bab19d")
        hedge(p,rng,x,-.658,w-.04,.278,.268)
    for j in range(4):
        ink(p,-7.419,1.164+j*.394,-.332,2.766,.011,"d9cebb")
    for x in (-7.749,11.579):
        p.rod((x,.302,-.706),(x,1.021,-.706),.043,"625244",n=8)
        crown(p,x,1.047,-.706,.354,"53753e",rng)
    # Stone pavement and expansion joints along the outer walls.
    for i in range(-12,16):
        for j in range(5):
            a=i*.755
            b=-.984-.684*j
            if abs(a)<3.5: continue
            p.slab((a,.049,b),(.747,.031,.672),
                   ("ccc3b3","c1bcaf","c7c2b6","d1c9bc")[(j+i)%4],"Kraft")
    for sign in (-1,1):
        for j in range(5):
            p.slab((sign*4.786,.046,.874-.328*j),(1.701,.028,.316),"c4bdb2","Kraft")
    for a in (-2.76,2.76):
        p.slab((a,.044,-1.73),(.064,.013,4.434),"d6ab57")
    for a in (-2.108,-1.68,-1.252,1.252,1.68,2.108):
        p.slab((a,.049,-3.424),(.279,.013,.292),"edd391")
    # Green canopy framing the east wall and the red-brick theatre.
    for x,z in ((-8.436,.725),(11.353,.836),(13.353,2.281)):
        p.rod((x,0,z),(x+.063,3.362,z+.06),.129,"674735",n=8,top=.071)
        for j in range(8):
            a=tau*j/8
            tip=(x+1.233*cos(a),3.952+.334*(j%3),z+1.125*sin(a))
            p.rod((x,1.993+j*.154,z),tip,.062,"745947",n=7,top=.024)
            crown(p,*tip,1.241,rng.choice(("4e7436","65934b","678e47")),rng)
        crown(p,x,5.056,z,1.494,"6d9a4d",rng)

def masonry(p,rng,w,h,z,dye,n,rows):
    """Running bond. Keep the stone courses legible at walking distance."""
    bh=h/rows
    bw=w/n
    for j in range(rows):
        for i in range(n+j%2):
            x0=max(-w*.5,-w*.5+bw*(i-.5*(j%2)))
            x1=min(w*.5,x0+bw if not (j%2 and i==0) else x0+.5*bw)
            ink(p,(x0+x1)/2,(j+.5)*bh,z,x1-x0-.009,bh-.009,
                tint(dye,rng.uniform(.018,.142),rng.choice(("f6b580","843c2f"))))


def glazing(p,x,y,z,w,h,n,rows=2):
    p.slab((x,y,z+.071),(w+.132,h+.126,.151),"342f2a","Card","6a4f39")
    for col in range(n):
        for j in range(rows):
            a=x+w*((col+.5)/n-.5)
            b=y+h*((j+.5)/rows-.5)
            dye=(("3c4f52","526469","4e5e62","5f6762") if j==0 else
                 ("b48c63","c49a6a","abb2ad","b59c7f") if j==1 else
                 ("ccaa81","d2b18e","bfaa86","dfc496"))[(col+j)%4]
            ink(p,a,b,z-.029,w/n-.046,h/rows-.054,dye,"Window")
            ink(p,a,b+h/rows*.5-.043,z-.036,w/n-.053,.021,"baa983")
    for j in range(n+1):
        p.slab((x+w*(j/n-.5),y,z-.052),(.043,h+.115,.083),"46372e")
    p.slab((x,y-h*.5-.046,z-.061),(w+.194,.093,.202),"603b32","Kraft")


def theatre(book,s,p):
    z=-s.d/2
    rng=Random(4100)
    book.block((0,0,0),s.w,s.d,8.79,parent=p)
    # Ochre auditorium and high fly tower behind the low street-facing lobby.
    p.local((0,0,z))
    p.slab((0,2.572,5.506),(16.26,5.144,7.93),"b97548","Kraft","a66644")
    tile(p,0,5.164,5.506,16.53,8.199,.446,5,.146)
    x=2.421
    p.slab((x,6.47,5.996),(5.553,3.746,6.11),"ba7950","Kraft","a86b45")
    for yaw in (0,90,180,270):
        p.local((x,0,z+5.996),(0,yaw,0))
        span,front=(6.11,-2.7765) if yaw%180 else (5.553,-3.055)
        for j in range(16):
            ink(p,0,5.675+.157*j,front-.011,span,.013,"aa6747")
            if j in (3,8,11):
                ink(p,0,5.712+.157*j,front-.012,span,.032,"ca875b")
        for j in range(4 if yaw%180==0 else 6):
            a=span*((j+.72)/(4.44 if yaw%180==0 else 6.44)-.5)
            ink(p,a,7.523,front-.022,.206,.563,"3a302b")
            ink(p,a+.084,7.523,front-.028,.038,.563,"885134")
        for sign in (-1,1):
            p.slab((sign*(span/2-.102),6.91,front-.029),(.047,2.811,.071),"6f4432")
    p.local((0,0,z))
    tile(p,x,8.339,5.996,5.869,6.45,.413,5,.134)
    # Slotted windows and lower glass foyer on the east approach.
    for j in range(7):
        ink(p,-7.568+j*.417,4.711,1.509,.115,.352,"543a2d")
    glazing(p,-6.455,2.491,1.461,2.267,1.576,5)
    tile(p,-6.364,3.456,1.312,3.59,1.056,.246,3)
    p.slab((-2.926,2.27,1.384),(4.31,4.534,1.759),"ba774d","Kraft")
    glazing(p,-2.871,2.96,.388,4.002,2.593,8,3)
    tile(p,-2.946,4.522,1.278,4.592,2.282,.449,5)
    # Polished red stone return, full-width upper ribbon and stepped glass doors.
    p.slab((3.434,2.251,1.834),(8.983,4.502,3.536),"9a513b","Kraft","9d583e")
    p.local((3.434,0,z))
    masonry(p,rng,8.958,4.507,.052,"bd7051",19,14)
    tile(p,0,4.546,1.684,9.284,3.971,.421,5)
    glazing(p,1.038,3.16,-.027,5.889,1.288,12)
    p.slab((1.074,1.071,-.044),(5.716,2.078,.246),"432b26")
    glazing(p,1.074,1.046,-.203,4.928,1.614,8)
    for side in (-1,1):
        a=1.074+side*1.998
        p.slab((a,1.072,-.319),(.347,1.986,.297),"dcddd1","Card","bcae97")
        for j in range(3):
            ink(p,a,.474+j*.573,-.476,.355,.038,"4d4640")
        for j in range(2):
            ink(p,1.074+side*3.022,1.086+j*.416,-.009,.381,.389,"e2b752")
            for k in range(3):
                ink(p,1.074+side*3.022,.982+j*.416+k*.068,-.014,.283,.016,"905d32")
        p.slab((1.074+.089*side,1.013,-.367),(.044,.38,.066),CREAM)
    for j in range(3):
        p.slab((1.074,.091+j*.082,-.643+j*.126),(5.882,.097,1.413-j*.251),"9d8f80","Card","625551")
    tile(p,1.047,2.033,-.339,6.766,1.324,.263,3)
    medallion(p,-3.295,3.245,-.041,.243)
    plate=book.part("Plate_"+s.id,(.139,2.606,z-.048),parent=p)
    plate.slab((0,0,0),(2.217,.511,.071),"b8684d")
    for j in range(3):
        ink(p,-3.287,2.163-.153*j,-.021,1.704-j*.155,.032,"e1b297")
    p.local((7.935,0,z+1.963),(0,-90,0))
    glazing(p,0,3.18,-.036,2.992,1.244,6)
    glazing(p,0,1.15,-.032,2.584,.971,5)
    p.local((0,0,z))
    # A curved flower border beside the theatre lawn, outside the door path.
    for j in range(22):
        x=4.689+j*.233
        b=-4.906-.072*(x-6.145)**2
        p.slab((x,.127,b),(.239,.201,.48),"8a8964")
        for k in (-1,1):
            v=b+.181*k
            crown(p,x,.271,v,.186,"709344",rng)
            for step in (-.064,.044):
                p.disc((x+step,.411+rng.uniform(-.016,.02),v+step),.081,.059,
                       rng.choice(("d34264","ec6e77","bb3652","f5b4a0")),n=6)
    # Paved walk and hedges frame the lawn. Leave the arrival point unobstructed.
    p.slab((2.697,.05,-1.119),(10.709,.029,2.395),"d8cfc4")
    p.slab((3.782,.065,-1.781),(7.87,.023,.193),"ac7d65")
    hedge(p,rng,-4.491,-.45,5.113,height=.421)
    hedge(p,rng,7.731,-1.182,1.321,height=.381)
    for x in (-6.321,-3.582,7.641):
        p.slab((x,.166,-.953),(.92,.316,.84),"97816b")
        p.rod((x,.12,-.92),(x+.048,1.533,-.83),.079,"564630",n=7)
        for j in range(6):
            a=tau*j/6
            crown(p,x+.509*sin(a),1.651+.3*(j%2),-.91+.473*cos(a),.734,
                  "628540" if j%2 else "4d7042",rng)
        crown(p,x,2.293,-.921,.817,"6d9145",rng)
    for x in (-7.447,6.73):
        p.disc((x,.196,-2.213),.139,.32,IRON,n=9)
        p.rod((x,.132,-2.213),(x,2.383,-2.213),.058,IRON,n=9,top=.032)
        for j in (-1,0,1):
            a=x+.306*j
            h=2.021 if j else 2.309
            p.beam((x,1.724,-2.213),(a,h,-2.213),.062,IRON)
            p.rod((a,h,-2.213),(a,h+.309,-2.213),.087,"ffdda1","Lamplight",n=6,top=.155)
            p.rod((a,h+.309,-2.213),(a,h+.441,-2.213),.187,IRON,n=6,top=.024)
            for k in (-1,1):
                p.beam((a+.076*k,h,-2.268),(a+.144*k,h+.31,-2.286),.022,IRON)
    p.local()

