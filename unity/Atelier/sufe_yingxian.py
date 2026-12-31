"""Yingxian Library. Coordinates in the entrance frame: pavement at y=.07,
front face z=0, interior z>0. Exterior remains inside one campus wall."""
from math import sin, cos, tau
from random import Random

from craft import CREAM, tint

ASHLAR="f6f5ee"
JAMB="d3d2c9"
MULLION="364f58"
ALU="849699"
SEAL="213d49"
METAL="899c9e"
PITCH=1.61
ROOF=13.78


def ink(p,x,y,z,w,h,dye,stock="Card"):
    """Print a detail on a vertical surface facing the street."""
    a,b=w/2,h/2
    p.face([(x-a,y-b,z),(x-a,y+b,z),(x+a,y+b,z),(x+a,y-b,z)],dye,stock)


def recess(p,x,y,w,h,depth,dye,frame=True):
    """Splayed stone reveals, with a second darker return against the sash."""
    def corners(z,b):
        return [(x+sx*(w/2-b),y+sy*(h/2-b),z) for sx,sy in ((-1,-1),(-1,1),(1,1),(1,-1))]
    edge=corners(0,0)
    for z,b,colors in [
        (.041,.029,("e0ddd4","c5c3b9","e7e7df","fffdf6")),
        (depth-.055,.034,("cfc9ba","98978e","bdbbae","eeeadf")),
        (depth,.069,("827f78","6f726e","85857e","b9b7aa"))]:
        inner=corners(z,b)
        for j in range(4):
            k=(j+1)%4
            p.face([edge[j],edge[k],inner[k],inner[j]],colors[j])
        edge=inner
    ink(p,x,y,depth+.001,w-.13,h-.13,dye,"Window")
    if frame:
        ink(p,x,y+.077*h,depth-.011,w-.102,.038,MULLION)
        ink(p,x,y+.077*h+.022,depth-.012,w-.102,.012,"c4cdca")
        ink(p,x,y,depth-.018,.038,h-.112,MULLION)
        ink(p,x,y-.394*h,depth-.017,w-.115,.035,MULLION)


def upper(p,w,n,rng):
    # Finer divisions at the corners and the two flanking strips of louvres.
    span=(w-.68)/n
    start=-w/2+.34
    glass=("568397","6993a6","7a9da9","708e97","85a7ad")
    for j in range(5):
        base=5.46+j*PITCH
        height=1.29 if j==4 else 1.10
        centre=base+height/2
        head=base+height
        top=base+PITCH if j<4 else ROOF
        ink(p,0,(head+top)/2,0,w,top-head,ASHLAR)
        ink(p,0,head+.014,-.003,w,.024,"dad9cf")
        ink(p,0,top-.009,-.004,w,.016,"c7c7be")
        for i in range(n):
            x=start+(i+.5)*span
            grill=n==16 and i in (5,10)
            hole=span*(.38 if grill else (.825 if i%4 in (1,2) else .794))
            # Continuous strips between openings. The recess is a hole, not a decal.
            for side in (-1,1):
                extra=.34 if (side==-1 and i==0 or side==1 and i==n-1) else 0
                size=(span-hole)*.5+extra
                ink(p,x+side*(hole+size)/2,centre,0,size,height,ASHLAR)
            depth=.39 if not grill else .24
            shade=glass[min(4,(j+1)//2+rng.randrange(3))]
            recess(p,x,centre,hole,height,depth,shade,not grill)
            if grill:
                for k in range(10):
                    ink(p,x,base+.125+k*(height-.23)/9,.202,hole-.114,.046,"7b8683")
            else:
                # Transom reflected sky, drawn blinds and occasional open awnings.
                color=rng.choice(["e1d6b7","b6bfb4","ccc9b8"] if rng.random()<.24 else ["789cab","89abb9","80a6b8"])
                ink(p,x,centre+height*.268,.386,hole-.143,height*.345,color,"Window")
                if rng.random()<.12:
                    p.slab((x,centre-.154,.305),(hole-.11,.047,.163),MULLION)
                    ink(p,x,centre-.051,.375,hole-.181,.137,"28404a")
            if i%2==0:
                ink(p,x-span/2,head+.153,-.004,.015,.294,"babbb1")
    p.slab((0,ROOF+.052,.088),(w+.081,.106,.263),"fbfbf4","Card",JAMB)


def entry_bays(p,w):
    span=(w-.68)/16
    # Deep-set piano nobile. The name is fixed to its lintel, well above the canopy.
    for level,(a,b) in enumerate(((.088,2.37),(2.74,4.684))):
        for i in range(16):
            if not level and 6<=i<=9: continue
            x=(i-7.5)*span
            y=(a+b)/2
            grill=i in (5,10)
            hole=span*(.55 if grill else .799)
            for side in (-1,1):
                extra=.34 if (side==-1 and i==0 or side==1 and i==15) else 0
                size=(span-hole)/2+extra
                ink(p,x+side*(hole+size)/2,y,0,size,b-a,ASHLAR)
            depth=.54 if not grill else .26
            recess(p,x,y,hole,b-a,depth,"375967" if not level else "7995a0",not grill)
            if grill:
                for j in range(19):
                    ink(p,x,a+.12+(b-a-.24)*j/18,.213,hole-.105,.048,"6d7777")
            elif level and 6<=i<=9:
                # Narrow secondary pier inside each of the four large upper openings.
                p.slab((x,y,.32),(.18,b-a,.47),ASHLAR,"Card","cccaba")
            else:
                ink(p,x,y+(b-a)*.255,.531,hole-.143,(b-a)*.32,
                    "7797a1" if not level else "a3b5b6","Window")
    for y,t in ((2.555,.37),(5.072,.776)):
        p.slab((0,y,.23),(w,t,.46),ASHLAR,"Card","dfded5")
        for j in range(-7,8):
            ink(p,j*span,y,-.008,.012,t,"cacac1")
    for side in (-1,1):
        x=2*span*side
        p.slab((x-side*.081,1.22,.421),(.17,2.336,.843),ASHLAR,"Card",JAMB)
    # Sliding doors, seen through the steel surround. Inner light behind transom panes.
    # A shallow diorama through the lower glazing. The wall collider stays intact.
    p.slab((0,1.247,2.769),(7.21,2.422,.067),"3f5152")
    p.slab((0,.186,1.689),(7.31,.067,2.146),"b4a791")
    p.slab((0,2.339,1.689),(7.31,.111,2.168),"605752")
    for side in (-1,1):
        p.slab((side*3.146,1.24,1.716),(.122,2.206,2.05),"73726a")
        for k in range(3):
            x=side*(.709+.945*k)
            p.slab((x,2.264,1.662),(.09,.035,.888),"ffecb6","Lamplight")
            p.slab((x,.498,1.701),(.192,.553,.605),"b9bbc0")
            p.slab((x,.795,1.701),(.222,.063,.625),MULLION)
            p.slab((x,.831,1.478),(.121,.022,.075),"79eed8")
            for j in range(4):
                ink(p,x,.689+j*.367,2.714,.821,.061,"bd885b")
                for i in range(8):
                    ink(p,x+(i-3.5)*.097,.861+j*.367,2.709,.083,.24-(i%3)*.034,
                        ("968671","957356","5b7775","c1955a","a5a197")[(i+j+k)%5])
    for i in range(12):
        x=(i-5.5)*.512
        ink(p,x,.934,.798,.495,1.45,("426c75","668b99","447479")[i%3],"Cellophane")
        for k in range(2):
            ink(p,x,1.83+k*.338,.794,.492,.307,
                ("769298","66888e","8ca6ac","60828b")[(i+2*k)%4],"Window")
        ink(p,x,1.035,.787,.495,.075,"1e5b9b")
        ink(p,x,1.079,.782,.495,.013,"6ca2c2")
        if i in (2,3,8,9):
            p.slab((x+(.19 if i%2==0 else -.19),.94,.723),(.029,.47,.054),"d9dacc")
    for i in range(-6,7):
        p.slab((i*.512,1.247,.748),(.092 if i%3==0 else .042,2.24,.124),MULLION)
        ink(p,i*.512,1.257,.681,.018,2.213,ALU)
    for y in (.206,1.652,1.996,2.325):
        p.slab((0,y,.752),(6.22,.055,.148),MULLION)
    p.slab((0,1.21,.53),(.208,2.36,.578),ASHLAR,"Card",JAMB)
    for j in range(3):
        p.slab((0,.097+j*.059,-.336+j*.163),(7.176-.075*j,.063,2.36-j*.326),
               "c1bdb6","Card","928e88")
        ink(p,0,.109+j*.059,-1.523+j*.326,7.174-.075*j,.014,"eae7da")
    for side in (-1,1):
        x=side*3.418
        for z in (-1.331,.066):
            p.rod((x,.194,z),(x,.802+.132*z,z),.023,METAL,n=7)
        for y in (.515,.826):
            p.rod((x,y-.189,-1.49),(x,y,.122),.029,"c4cece",n=7)
        p.slab((side*3.867,1.597,-.037),(.416,.475,.085),"445358")
        for j in range(5):
            ink(p,side*3.867,1.745-j*.061,-.084,.308 if j!=3 else .18,.018,CREAM)


def canopy(p):
    # Tension rods, clevis plates, laminated panels, underside grid and downlights.
    for j in range(-5,6):
        x=j*.765
        p.slab((x,2.471,-1.132),(.05,.126,2.55),"425458","Card","495658")
        p.slab((x,2.405,-1.132),(.094,.023,2.55),METAL)
        if j<5:
            p.slab((x+.3825,2.551,-1.211),(.756,.024,2.398),"88bac4","Cellophane")
        if j%2==0:
            p.rod((x,3.446,-.042),(x,2.536,-2.125),.022,METAL,n=8)
            for y,z in ((3.446,-.042),(2.576,-2.116)):
                p.slab((x,y,z),(.087,.134,.086),"667270")
                p.rod((x-.062,y,z),(x+.062,y,z),.026,"ced1bf",n=8)
        for z in (-.208,-1.257,-2.334):
            p.slab((x,2.577,z),(.087,.039,.099),"445052")
    for j in range(5):
        z=-.008-j*.601
        p.slab((0,2.476,z),(7.718,.099,.039),MULLION)
        p.slab((0,2.412,z),(7.756,.021,.065),ALU)
    for x in (-2.677,-.3825,1.912):
        p.disc((x,2.429,-1.211),.123,.073,"344449",n=10)
        p.disc((x,2.383,-1.211),.087,.021,"fff2c3","Lamplight",n=10)
    p.slab((0,2.536,-2.436),(7.751,.058,.035),"a5c2c5")


def stair_end(p,d,rng):
    # Narrow west end with stepped blue-glass projecting stair and tilted vents.
    p.slab((0,ROOF/2,.238),(d,ROOF,.476),"e2e2de","Card","c4c6c3")
    for j in range(1,36):
        y=j*.378
        ink(p,0,y,-.004,d,.011,"babfbd")
        for k in range(-6,7):
            x=(k+.5*(j%2))*.846
            if abs(x)<d*.5-.1:
                ink(p,x,y-.189,-.006,.012,.365,"c2c6c1")
    p.slab((0,6.591,-.149),(3.575,13.15,.295),SEAL)
    for j in range(21):
        for col in range(6):
            x=(col-2.5)*.58
            y=.419+j*.617
            ink(p,x,y,-.302,.533,.563,rng.choice(("426874","618ca1","6f99aa","537e92")),"Window")
            if j in (4,9,14,17) and col in (1,2,3,4):
                p.beam((x,y+.28,-.321),(x,y-.235,-.519),.034,"597786","Window",.541,(1,0,0))
                p.slab((x,y-.238,-.517),(.568,.05,.064),SEAL)
        if j%3==0:
            p.slab((0,y-.316,-.334),(3.626,.066,.102),SEAL)
    for i in range(7):
        ink(p,d*.359,.959+i*1.839,-.014,.392,.153,"243843")
        ink(p,-d*.302,1.075+i*1.839,-.019,.598,.846,"54666b","Window")


def shell(p,w,d):
    rng=Random(1917)
    span=d*.772
    p.slab((0,ROOF/2,(span+2.45)*.5),(w-1.32,ROOF,span-3.56),"50616d")
    entry_bays(p,w)
    upper(p,w,16,rng)
    p.local((-w/2,0,span/2),(0,90,0))
    stair_end(p,span,rng)
    p.local((w/2,0,span/2),(0,-90,0))
    upper(p,span,6,rng)
    for level in range(3):
        for col in range(6):
            x=(col-2.5)*(span-.68)/6
            ink(p,x,.945+level*1.742,-.008,1.24,1.133,"587480","Window")
            ink(p,x,.945+level*1.742,-.015,.054,1.14,SEAL)
    p.local((0,0,span),(0,180,0))
    upper(p,w,16,rng)
    p.local()
    # Low reading wing steps back behind the main facade, clear of the stairwell.
    p.slab((0,2.736,span-.151),(w-.19,5.449,.326),"d3d4cc")
    for side in (-1,1):
        p.slab((side*(w*.5-.063),2.736,span/2),(.103,5.449,span-.041),"d3d4cc")
    p.slab((0,4.167,(span+d)/2),(w*.811,8.334,d-span),"e2e1d8")
    for j in range(5):
        ink_z=d+.009
        p.slab((0,.929+j*1.607,ink_z),(w*.773,1.091,.052),"688799","Window")
    for i in range(-7,8):
        p.slab((i*w*.052,4.12,d+.058),(.32,8.266,.154),ASHLAR)
    p.slab((0,8.364,(span+d)/2),(w*.82,.14,d-span+.16),ASHLAR)
    p.slab((0,ROOF-.205,span/2),(w-.21,.15,span-.22),"7d8588","Kraft")
    for side in (-1,1):
        x=side*(w*.38)
        p.slab((x,ROOF+.06,span*.667),(3.72,1.03,2.16),JAMB)
        p.slab((x,ROOF+.618,span*.667),(3.85,.137,2.28),ASHLAR)
        for i in range(7):
            a=side*(1.4+i*.891)
            p.slab((a,ROOF-.016,span*.69),(.732,.636,1.29),"bab7ac")
            p.disc((a,ROOF+.306,span*.69),.276,.055,"646f6c",n=11)

def moped(p,dye):
    tire="202731"
    for x in (-.409,.409):
        p.local((x,.204,.053),(90,0,0))
        p.ring((0,0,0),.202,.054,.106,tire,n=16)
        p.ring((0,-.011,0),.15,.027,.084,"a5adb3",n=12)
        p.disc((0,-.053,0),.086,.115,"657178",n=12)
        for j in range(3):
            a=j*tau/6
            dx,dz=.143*cos(a),.143*sin(a)
            p.beam((-dx,-.05,-dz),(dx,-.05,dz),.02,"a0a5aa")
    p.local()
    p.slab((0,.203,0),(.68,.081,.245),tire)
    p.cut([(-.634,.29),(-.571,.447),(-.119,.479),(-.041,.29),(-.22,.232)],-.156,.312,dye,"Card",tint(dye,.23))
    p.cut([(-.56,.433),(-.54,.518),(-.433,.545),(-.072,.513),(-.049,.436)],-.153,.306,"272c36")
    p.cut([(.072,.19),(.19,.213),(.514,.528),(.41,.579),(.315,.496)],-.116,.232,dye)
    p.beam((.416,.183,0),(.324,.663,0),.055,ALU)
    p.oval((-.564,.372,-.164),.063,.089,.01,"e2472a",n=9)
    p.slab((-.384,.328,-.164),(.188,.036,.012),"c7d7d5")
    p.slab((.394,.634,0),(.139,.125,.275),dye)
    p.slab((.473,.643,0),(.027,.078,.174),"ffeba9")
    p.slab((-.641,.30,0),(.034,.092,.226),"f3e9cb")
    p.slab((.285,.667,0),(.041,.048,.527),tire)
    for side in (-1,1):
        p.rod((.346,.665,.129*side),(.382,.816,.246*side),.011,ALU,n=5)
        p.disc((.381,.818,.246*side),.062,.05,"273039",n=8,depth=.034)
    if dye in ("295973","a43333"):
        p.slab((-.559,.575,0),(.242,.174,.333),"343944")
        p.slab((-.559,.676,0),(.253,.058,.343),dye)
        p.slab((-.692,.602,0),(.019,.058,.283),"e95032")
    else:
        p.slab((.542,.498,0),(.165,.18,.254),"424851")
        p.slab((.542,.586,0),(.179,.023,.264),"a1aaab")


def parking(book,parent,z):
    # Same chassis instances with staggered stands, seats and rear boxes.
    rng=Random(111)
    versions=[]
    colors=("295973","a43333","d0dad8","608f94")
    for side,count in ((-1,11),(1,7)):
        for j in range(count):
            x=side*(4.453+j*.593)
            index=j if len(versions)<4 else rng.randrange(4)
            at=(x,.086,z-1.033+rng.uniform(-.124,.106))
            angle=(0,-61+rng.uniform(-9,8)+(180 if j%5==4 else 0),0)
            if len(versions)<4:
                bike=book.part("YingxianMoped%d"%index,at,angle,parent)
                moped(bike,colors[index])
                versions.append(bike)
            else:
                book.link(versions[index],"YingxianParking%d_%02d"%(side+1,j),at,angle,parent)
            parent.disc((x,.087,z-1.045),.296,.004,"817c71",n=9,depth=.623)


def paving(p):
    # The original game path is beneath the plaza. Keep paving below the avatar.
    p.slab((0,.046,-2.06),(26.997,.035,4.191),"ada797","Kraft")
    rng=Random(77)
    for j in range(13):
        for i in range(41):
            x=(i-20)*.644+.161*(2*(j%2)-1)
            z=-(j+.5)*.317
            tone=rng.choice(("c9c6b9","ceccbf","cbc9be","cbc8bf","c2c3b8"))
            if j in (8,11):tone="a28477"
            if j==0 or abs(x)<3.73 and j<6:tone=tint(tone,.18,"605b58")
            a,b=.317,.153
            p.face([(x-a,.068,z-b),(x-a,.068,z+b),(x+a,.068,z+b),(x+a,.068,z-b)],tone)
    for side in (-1,1):
        for j in range(2):
            p.slab((side*(5.47+j*.65),.073,-2.267),(.56,.012,.037),CREAM)
    p.slab((0,.063,-4.126),(27,.043,.152),"e0dfd1")
    for i in range(3):
        p.slab((0,.078,-3.168-i*.077),(26.817,.019,.038),"d7b97e")


def crown(p,x,y,z,r,color,rng):
    # Folded leaves in small irregular clumps rather than a single conical crown.
    rings=[]
    for level,(height,rad) in enumerate(((-.71,.52),(-.211,1),(.483,.79),(.811,.38))):
        ring=[]
        for i in range(7):
            a=(i+.38*level)*tau/7
            h=r*rad*rng.uniform(.81,1.17)
            ring.append((x+h*cos(a),y+r*(height+rng.uniform(-.126,.126)),z+h*sin(a)))
        rings.append(ring)
    p.face(rings[0],tint(color,.38,"274530"))
    p.face(reversed(rings[3]),tint(color,.18),"Card")
    for j in range(3):
        for i in range(7):
            k=(i+1)%7
            a,b=rings[j],rings[j+1]
            c=tint(color,rng.uniform(.02,.191)+.051*j,"dae68b" if j else "2d5739")
            p.face([a[i],b[i],a[k]],c)
            p.face([a[k],b[i],b[k]],tint(c,.104,"73883f"))


def grove(p):
    rng=Random(718)
    for x,z,rise in [(-12.43,-1.86,3.18),(11.706,-.897,3.492),
                     (-15.98,9.76,3.306),(14.767,6.994,3.112)]:
        p.slab((x,.182,z),(1.78,.349,1.633),"b0a797","Kraft")
        p.slab((x,.379,z),(1.829,.084,1.668),"d5caba")
        p.slab((x,.433,z),(1.626,.035,1.486),"725c46")
        p.rod((x,.371,z),(x+.18,rise,z),.155,"706047","Kraft",n=8,top=.076)
        for j in range(8):
            a=j*2.4
            dx,dz=cos(a),sin(a)
            crown(p,x+.622*dx,.562,z+.516*dz,.381,"729345",rng)
            mid=(x+.176+.65*dx,2.456+j*.143,z+.649*dz)
            tip=(x+1.39*dx,rise+.53+j*.23,z+1.41*dz)
            p.rod((x+.137,1.439+j*.211,z),mid,.074,"726048",n=6,top=.051)
            p.rod(mid,tip,.051,"817358",n=5,top=.019)
            color=rng.choice(("729342","6c903f","678c48","8ca549","7da651"))
            crown(p,*tip,rng.uniform(.796,1.31),color,rng)
            crown(p,tip[0]+.5*dz,tip[1]+.576,tip[2]+.365*dx,.81,tint(color,.18,"efda63"),rng)
        crown(p,x,rise+2.317,z,1.689,"96ad4c",rng)


def boulder(book,parent,z):
    at=(-16.72,0,z+4.756)
    p=book.part("YingxianStone",at,(0,66,0),parent)
    p.disc((0,.063,.239),2.369,.069,"90a462","Kraft",n=19,depth=1.43)
    p.cut([(-1.649,.086),(-1.897,.605),(-1.747,.871),(-1.021,.926),
           (-.162,1.211),(.813,1.263),(1.437,1.011),(1.616,.597),(1.453,.046)],
          -.339,.855,"968976","Kraft","8d7b60")
    for i in range(5):
        x=-1.819+i*.379
        p.rod((x,.087,-.563),(x+.087,.235+(i%3)*.094,-.551),.253,"b9a381","Kraft",n=6,top=.154)
    p.rod((2.143,0,.786),(2.143,2.781,.786),.032,"829195",n=8)
    p.beam((2.143,2.765,.786),(2.083,3.057,.52),.06,ALU)
    p.slab((2.083,3.064,.389),(.168,.091,.384),MULLION)
    p.slab((2.083,3.012,.389),(.146,.013,.288),"fffac5","Lamplight")


def yingxian(book,s,p):
    z=-s.d/2
    book.block((0,0,0),s.w,s.d,ROOF,parent=p)
    shell(book.part("YingxianStonework",(0,0,z),parent=p),s.w,s.d)
    canopy(book.part("YingxianCanopy",(0,0,z),parent=p))
    paving(book.part("YingxianPaving",(0,0,z),parent=p))
    grove(book.part("YingxianGrove",(0,0,z),parent=p))
    boulder(book,p,z)
    parking(book,p,z)
    plate=book.part("Plate_"+s.id,(0,5.074,z-.024),parent=p)
    plate.slab((0,0,0),(4.128,.746,.045),ASHLAR)

