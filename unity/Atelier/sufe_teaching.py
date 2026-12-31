"""East teaching court. Local -Z faces the lawn; levels are in game metres."""
from random import Random
from craft import CREAM
from sufe_colleges import tree, bicycle, hedge
from sufe_guoding import tile
from sufe_yingxian import ink

STONE = "f7efe1"
JOINT = "b9a994"
FRAME = "394a50"
METAL = "abb6b6"
PITCH = 3.18
DECK = 3.36
LINK_WIDTH = 2.46


def bay(p, x, y, w, seed, first):
    """Set the lights behind the masonry face. Pivot just the lower sash."""
    n = 5 if first else 3
    h = 1.97
    step = w/n
    ink(p,x,y,.164,w,h,FRAME)
    for i in range(n):
        u = x+(i-(n-1)/2)*step
        glint = ("48626b","324f55","425e63","526f77","5a7477")[(seed//2+i//2)%5]
        ink(p,u,y,.15,step-.037,h-.046,glint,"Window")
        ink(p,u,y+.638,.149,step-.041,.63,"79949f" if seed%4 else "64808d","Window")
        if i in (0,n-1) and seed%3==1:
            for j in range(5):
                ink(p,u+step*(j-2)*.162,y-.255,.118,step*.163,1.271-.018*(j%2),
                    ("a6b7b6","cccdbe","b3bfbd")[j%3])
        if i%2==0 or not first:
            p.slab((u,y+.3,.102),(step,.044,.071),METAL if first else FRAME)
        if i==0 and seed%5==2:
            ink(p,u,y-.344,.097,step-.04,1.209,"1d363a")
            p.local((u-step*.5,y-.344,.06),(0,39,0))
            for j in (0,1):
                p.slab((j*step,0,0),(.038,1.29,.047),FRAME)
                p.slab((step/2,(j-.5)*1.26,0),(step,.04,.049),FRAME)
            ink(p,step/2,0,0,step-.034,1.23,"86b4bc","Cellophane")
            p.local()
    for i in range(n+1):
        u=x+(i-n/2)*step
        p.slab((u,y,.103),(.042,h,.087),FRAME)
        if first:
            ink(p,u,y,.058,.026,h,METAL)
    p.slab((x,y-1.011,.03),(w+.137,.063,.377),"e7dfcd","Card",JOINT)


def face(book, root, name, at, yaw, span, count, first, main):
    p=book.part(name,at,(0,yaw,0),root)
    pitch=(span-.42)/count
    aperture=pitch*(.716 if first else .773)
    for k in range(4):
        y=1.845+k*PITCH
        # Keep the centre three bays on the ground floor for the glazed lobby.
        lo=0 if k==0 else y-PITCH+.99
        h=y-.99-lo
        if not main or k:
            p.slab((0,lo+h/2,.103),(span,h,.206),STONE,"Kraft",STONE)
        else:
            for hand in (-1,1):
                wing=(span-3*pitch)/2
                p.slab((hand*(span-wing)/2,h/2,.106),(wing,h,.212),STONE)
        for i in range(count):
            x=(i-(count-1)/2)*pitch
            if main and k==0 and abs(x)<1.4*pitch:
                continue
            bay(p,x,y,aperture,k*13+i*7+yaw//90,first)
            for hand in (-1,1):
                outer=i==(0 if hand<0 else count-1)
                width=(pitch-aperture)*.5+(.21 if outer else 0)
                u=x+hand*(aperture+width)/2
                p.slab((u,y,.115),(width-.008,1.98,.228),STONE,"Kraft",STONE)
                if not outer:
                    ink(p,u+hand*width/2,y,.002,.012,1.98,JOINT)
            if k:
                ink(p,x,lo+.005,-.002,pitch,.012,"cab9a7")
    p.slab((0,12.48,.098),(span,.213,.199),STONE)
    if not main:
        return
    for hand in (-1,1):
        x=hand*pitch*(count//2-.5)
        p.rod((x,.134,-.077),(x,12.55,-.077),.057,FRAME,n=7)
        p.rod((x,12.31,-.077),(x,12.55,-.077),.068,"b4ada1",n=7,top=.129)
        for k in range(8):
            p.slab((x,.451+k*1.58,-.062),(.164,.043,.207),"536060")
    # Copper characters between the upper two rows of windows.
    panel=book.part("Plate_"+root.name,(0,1.845+2.5*PITCH,-.011),parent=p)
    panel.slab((0,0,0),(5.9,1.148,.023),STONE,"Kraft")


def lobby(p, span):
    # Glazed doors backed by a shallow classroom display. No traversable interior.
    p.slab((0,1.51,1.74),(span,2.98,.061),"78918b")
    p.slab((0,.075,.84),(span,.09,1.84),"9f9482")
    p.slab((0,2.788,.77),(span,.102,1.942),"dcc8ac")
    p.slab((0,1.54,1.67),(2.6,1.126,.07),"275452","Kraft","ad855a")
    for j in range(4):
        ink(p,-.931+j*.61,1.545,1.627,.471,.693,"f3d692" if not j else "eee7ce")
        for k in range(5):
            ink(p,-.931+j*.61,1.739-.095*k,1.626,.307 if k else .178,.021,"877254")
    for hand in (-1,1):
        p.slab((hand*(span/2-.08),1.46,.81),(.165,2.92,1.81),JOINT)
        p.slab((hand*2.58,.503,1.11),(1.36,.83,.52),"b7875a")
        p.slab((hand*2.58,.953,1.11),(1.46,.085,.56),"e9ca96")
        p.slab((hand*1.85,2.712,.61),(1.417,.05,.247),"fff4c8")
    step=span/3
    for j in (-1,0,1):
        x=j*step
        for hand in (-1,1):
            p.slab((x+hand*(step/2-.163),1.446,-.008),(.312,2.87,.242),"decaae","Kraft",JOINT)
        w=step-.64
        for i in range(3):
            p.slab((x+(i-1)*w/2,1.395,-.085),(.059,2.56,.074),FRAME)
        for h in (.189,2.491,2.683):
            p.slab((x,h,-.072),(w,.071,.077),FRAME)
        for hand in (-1,1):
            u=x+hand*w/4
            ink(p,u,1.429,-.082,w/2-.036,2.467,"47828e","Cellophane")
            ink(p,u,1.089,-.123,w/2-.024,.066,"3779a0")
            p.slab((x+hand*.105,1.087,-.175),(.038,.534,.051),"f2d392")
        p.slab((x,.152,-.448),(w+.15,.017,.523),"774039")
    for k in range(2):
        p.slab((0,.055+.056*k,-.451),(span+.57-.15*k,.059,1.48-.32*k),
               "c9c0af","Card","948779")

def porch(book,s,root,pitch,first):
    z=-s.d/2
    p=book.part(s.id+"Colonnade",(0,0,z),parent=root)
    lobby(p,3*pitch)
    w=4*pitch+.47
    depth=2.78 if first else 2.09
    p.slab((0,.045,-depth/2),(w+.36,.063,depth+.235),"c6bdae","Kraft")
    for i in range(5):
        p.slab((0,.078,-i*depth/4),(w+.312,.003,.014),"9b917f")
    for i in range(-6,7):
        p.slab((i*w/13,.078,-depth/2),(.015,.003,depth),"a99989")
    for hand in (-1,1):
        for j in (.5,1.5,2):
            x=hand*j*pitch
            zz=-depth+.323
            p.slab((x,1.589,zz),(.333,3.04,.402),STONE,"Kraft","bbab99")
            p.slab((x,.185,zz),(.395,.219,.442),"968b80")
            p.slab((x,3.024,zz),(.426,.158,.491),"ecdec8")
            book.block((x,0,z+zz),.375,.436,3.12,parent=root)
        for j in range(2):
            p.slab((hand*(2.07+j),3.041,-depth*.52),(.602,.037,.199),"fff5c9")
    p.slab((0,3.167,-depth*.49),(w+.103,.212,depth+.311),"fff3dc","Card","dfd6c5","bcad98")
    tile(p,0,3.31,-depth*.49,w+.148,depth+.354,1.262 if first else .883,11,.14)
    # Public bulletin case on the pier, with enamel door number and timetables.
    x=3*pitch/2+.548
    p.slab((x,1.435,-.129),(.818,1.061,.122),FRAME)
    ink(p,x,1.434,-.193,.746,.988,"f6ecd8")
    ink(p,x,1.847,-.199,.746,.137,"8c3731")
    for j in range(7):
        for hand in (-1,1):
            ink(p,x+hand*.18,1.698-j*.102,-.199,.303,.025,"80745f")
    p.slab((-x,1.731,-.15),(.557,.345,.08),"20435b")
    for i in range(1 if first else 2):
        ink(p,-x+i*.094-(0 if first else .047),1.731,-.193,.047,.195,CREAM)


def court(book,s,root,first):
    rng=Random(310 if first else 711)
    z=-s.d/2
    p=book.part(s.id+"Court",parent=root)
    for hand in (-1,1):
        x=hand*(s.w/2-1.65)
        depth=1.29 if first or hand<0 else .8
        hedge(p,x,z-depth,2.63,"668742",rng)
        book.block((x,0,z-depth),2.624,.436,.49,parent=root)
        # Leave the east end of Second clear under the link.
        if not first and hand>0:
            continue
        tree(p,x,z-depth,rng,1.27 if first else 1.03)
        book.block((x,0,z-depth),.34,.34,3.67,parent=root)
    if first:
        # Shade at the eastern end of the path. Keep the central walking band open.
        for zz in (z+.45, -z-1.14):
            tree(p,15.63,zz,rng,1.188)
            book.block((15.63,0,zz),.37,.37,3.68,parent=root)
        for side in (-1,1):
            u=side*6.89
            hedge(p,u,z-1.913,2.06,"759447",rng)
            book.block((u,0,z-1.913),2.06,.47,.445,parent=root)
        # Lamps on the lawn, well clear of both approach paths.
        for hand in (-1,1):
            x=hand*7.04
            p.rod((x,.04,z-6.08),(x,2.321,z-6.08),.081,"2f4546",n=8,top=.056)
            p.rod((x,2.321,z-6.08),(x,3.209,z-6.08),.064,CREAM,n=8)
            p.disc((x,3.238,z-6.08),.082,.033,FRAME,n=8)
            book.block((x,0,z-6.08),.152,.152,3.28,parent=root)
        # Bicycles on a terracotta strip against the north side.
        p.slab((-4.72,.051,-z+.947),(7.461,.041,1.796),"b46951","Kraft")
        for j in range(8):
            x=-7.89+j*.875
            p.slab((x,.073,-z+.955),(.026,.004,1.725),"eadac1")
            at=(x+.36,.078,-z+.863)
            angle=(0,82+12*(j%3),0)
            if j==0:
                bike=book.part("EastBike0",at,angle,root,scale=(1.19,)*3)
                bicycle(bike)
            else:
                book.link(bike,"EastBike"+str(j),at,angle,root,scale=(1.19,)*3)
        book.block((-4.52,0,-z+.878),7.171,1.617,1.089,parent=root)


def classroom(book,s,p):
    first=s.id=="First"
    w,d=s.w,s.d
    n=7 if first else 9
    pitch=(w-.42)/n
    book.block((0,0,0),w,d,14.06,parent=p)
    # Recess the central first-floor volume behind the transparent doors.
    p.slab((0,7.69,0),(w-.48,9.74,d-.48),"c8b9a4")
    p.slab((0,1.421,.924),(w-.48,2.842,d-2.33),"ae9d87")
    for hand in (-1,1):
        half=1.5*pitch
        edge=w*.5-.24
        p.slab((hand*(edge+half)/2,1.416,-d*.5+1.234),(edge-half,2.832,2.023),"b7a998")
    for yaw,label,offset in [(0,"South",(0,0,-d/2)),(180,"North",(0,0,d/2)),
                             (90,"West",(-w/2,0,0)),(270,"East",(w/2,0,0))]:
        end=yaw in (90,270)
        face(book,p,s.id+label,offset,yaw,d if end else w,2 if end else n,first,yaw==0)
    p.slab((0,12.598,0),(w+.33,.112,d+.29),"e6dac6","Card","baa899")
    tile(p,0,12.688,0,w+.511,d+.512,1.138,12,.185)
    # Roof garden, concealed behind the red tile parapet from the ground.
    p.slab((0,13.933,0),(w-.21,.028,d-.71),"cbc0aa","Kraft")
    for hand in (-1,1):
        for j in range(n):
            u=(j-(n-1)/2)*pitch
            p.slab((u,13.98,hand*1.316),(pitch-.136,.063,1.61),"958876","Card",FRAME)
            p.slab((u,14.034,hand*1.316),(pitch-.256,.052,1.49),
                   ("7f9751","9baa55","899d64")[j%3],"Leaf")
    for j in range(2*n):
        p.slab(((j-n+.5)*pitch*.5,13.96,0),(pitch*.5-.035,.04,.879),"ede5d4","Kraft")
    porch(book,s,p,pitch,first)
    court(book,s,p,first)


def covered_link(book,plan):
    """Enclosed link at level two. No supports or solid walls across the path."""
    a,b=plan.sites["First"],plan.sites["Second"]
    near,far=a.z+a.d/2,b.z-b.d/2
    length=far-near+.13
    x=b.x+b.w/2-2.7
    assert a.x-a.w/2 < x-LINK_WIDTH/2 < x+LINK_WIDTH/2 < a.x+a.w/2
    q=book.part("EastSecondFloorLink",(x,DECK,(near+far)/2),(0,90,0))
    q.slab((0,-.156,0),(length,.312,LINK_WIDTH),"b7aa97","Kraft","e8d9c8","968771")
    for i in range(3):
        u=(i-1)*length*.31
        q.slab((u,-.345,0),(.134,.074,LINK_WIDTH),"d8cab5")
        q.slab((u+.344,-.33,0),(.167,.04,.716),"fff0bc")
    for side in (-1,1):
        q.local(rot=(0,180 if side>0 else 0,0))
        z=-LINK_WIDTH/2
        q.slab((0,.306,z+.062),(length,.612,.124),STONE)
        q.slab((0,.63,z+.028),(length,.067,.203),JOINT)
        for j in range(5):
            u=(j-2)*length/5
            q.slab((u,1.42,z+.101),(length/5-.034,1.556,.018),"80a6a4","Cellophane")
            q.slab((u,1.44,z+.033),(.049,1.546,.074),FRAME)
            q.slab((u,1.851,z+.027),(length/5,.049,.089),FRAME)
        for j in range(6):
            u=(j-2.5)*length/5
            q.slab((u,1.421,z+.054),(.13 if j in (2,3) else .077,1.608,.117),
                   STONE if j in (2,3) else FRAME)
        q.slab((0,2.273,z+.064),(length,.175,.142),STONE)
    q.local()
    q.slab((0,2.38,0),(length,.108,LINK_WIDTH+.137),"f0e2cb")
    tile(q,0,2.474,0,length,LINK_WIDTH+.193,.798,7,.134)
    # Finish both landings in front of the existing exterior wall, inside the bridge.
    for hand in (-1,1):
        q.local((hand*(length/2-.277),0,0),(0,hand*90,0))
        q.slab((0,1.19,0),(LINK_WIDTH,2.38,.083),"e5dbca")
        q.slab((0,1.045,-.057),(1.82,2.09,.072),FRAME)
        for i in (-1,1):
            u=i*.447
            ink(q,u,1.068,-.097,.843,1.923,"51707a","Window")
            ink(q,u,1.062,-.104,.839,.061,"5586a8")
            q.slab((i*.114,1.043,-.135),(.04,.503,.05),"cfac73")
            q.slab((i*1.062,1.335,-.076),(.142,.204,.103),"567578")
        q.slab((0,2.208,-.078),(1.519,.222,.074),"1f424a")
    q.local()
    for j in range(10):
        u=(j-4.5)*(length-.118)/10
        for i in range(3):
            q.slab((u,.009,(i-1)*.71),((length-.118)/10-.015,.021,.703),
                   "e2d9c4" if i==1 else "c8c7b9","Kraft")
    for hand in (-1,1):
        q.slab((0,.14,hand*1.091),(length,.268,.071),"927e68")
        q.rod((-length/2,.973,hand*.994),(length/2,.973,hand*.994),.034,"865335")
        for j in range(6):
            u=(j-2.5)*length/5
            q.rod((u,.629,hand*1.111),(u,.973,hand*.994),.018,METAL,n=6)
    for i in (-1,0,1):
        q.slab((i*2.15,2.294,0),(.238,.068,1.247),FRAME)
        q.slab((i*2.15,2.254,0),(.21,.021,1.212),"fff2c9")

