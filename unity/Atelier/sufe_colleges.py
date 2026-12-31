"""Wudong facades and modular residence exteriors. No interiors implied."""
from math import sin, cos, pi
from random import Random
from craft import CREAM
from sufe_yingxian import ink, crown

IRON="354852"
STONE="e8dfca"


def doors(p,z):
    p.slab((0,1.04,z-.03),(2.36,2.08,.08),IRON)
    for side in (-1,1):
        ink(p,side*.565,1.044,z-.078,1.028,1.86,"538184","Window")
        p.slab((side*.105,1,z-.129),(.036,.58,.039),"d7bb8b")
    for k in range(2):
        p.slab((0,.067+k*.066,z-.665),(3.69-.18*k,.069,1.5-.31*k),"b4aaa0","Kraft","93897f")


def windows(p,span,z,floors,pitch,brick,split=False,dorm=False,entry=False):
    n=max(2,round((span-.84)/(1.83 if dorm else 2.26)))
    cell=(span-.78)/n
    for j in range(floors):
        y=pitch*(j+.557)
        for i in range(n):
            x=(i-(n-1)*.5)*cell
            if split and abs(x)<3.36:continue
            if entry and j==0 and abs(x)<2:continue
            w=cell*(.74 if dorm else .62)
            ink(p,x,y,z-.013,w+.104,1.12,IRON)
            for side in (-1,1):
                ink(p,x+side*w*.25,y,z-.023,w*.5-.046,1.01,
                    ("5f8796","7f9a9b","d0ae84","557885")[(i*7+j*3)%4],"Window")
            ink(p,x,y+.27,z-.031,w,.041,IRON)
            p.slab((x,y-.566,z-.029),(w+.19,.069,.126),brick)
            if dorm and j and (i+j)%4==0:
                p.slab((x-w*.28,y-.36,z-.114),(.51,.31,.215),"ded8c9","Kraft","998e79")
                ink(p,x-w*.28,y-.36,z-.227,.374,.219,"857c72")


def residence(book,s,p,label):
    w,d=s.w,s.d
    h=s.floors*1.7+.38
    book.block((0,0,0),w,d,h,parent=p)
    wall,trim=(("f0dcba","b45941"),("e9c39e","98483b"),("d7d1b9","6b7979"))[s.zone]
    p.slab((0,h*.5,0),(w,h,d),wall,"Kraft")
    p.slab((0,.22,0),(w+.06,.44,d+.06),"b9967e")
    for a in (0,180,90,270):
        side=a%180!=0
        span,z=(d,-w/2) if side else (w,-d/2)
        p.local(rot=(0,a,0))
        windows(p,span,z,s.floors,1.7,CREAM,dorm=True)
        if side:
            for j in range(s.floors):
                ink(p,0,j*1.7+.98,z-.153,.48,1.24,trim)
        else:
            for k in (-1,1):
                p.slab((k*(w/2-.135),h/2,z-.047),(.226,h,.12),trim)
    p.local()
    p.slab((0,h,0),(w+.24,.18,d+.26),CREAM,"Card","b59b85")
    for j in range(3):
        p.slab((0,h+.147+j*.118,0),(w+.17-.21*j,.12,d+.16-.31*j),trim)
    p.slab((w*.21,h+.75,0),(w*.215,.77,d*.44),wall)
    p.slab((w*.21,h+1.17,0),(w*.215+.18,.10,d*.44+.16),trim)
    z=-d/2
    doors(p,z-.12)
    p.slab((0,2.18,z-.56),(3.57,.16,1.43),trim)
    label(book,p,s,2.61,z-.32)


def faculty(book,s,p):
    """Keep the main footprints independent of the front details."""
    w,d=s.w,s.d
    z=-d/2
    gray=s.id in ("Stats","DataScience")
    pitch=2.02 if gray else 2.22
    h=pitch*s.floors+.48
    brick="bfb6ac" if gray else "c5ac8f"
    book.block((0,0,0),w,d,h+.18,parent=p)
    # Set the backing just behind the window reveals. End walls stay flush.
    reveal=0 if s.id=="Stats" else .117
    p.slab((0,h/2,reveal/2),(w,h,d-reveal),brick,"Kraft")
    p.slab((0,.18,0),(w+.054,.36,d+.06),"958477")
    p.slab((0,h-.022,0),(w+.127,.156,d+.148),STONE,"Card","a69884")
    p.slab((0,h+.096,0),(w-.21,.14,d-.21),"888682")
    # No end-wall windows in the joints of the continuous Third Hall row.
    faces={"InfoMgmt":(180,270), "Computing":(180,), "SouthHall":(90,180)}
    for a in faces.get(s.id,(90,180,270)):
        p.local(rot=(0,a,0))
        windows(p,w if a==180 else d,z if a==180 else -w/2,s.floors,pitch,STONE,
                entry=not gray and a==180)
    p.local()
    if not gray:
        third_rear(book,s,p)
        return south_bar(book,s,p,z)
    if s.id=="DataScience":
        return statistics(book,s,p,z)
    # The smaller Stats stop has no confirmed facade reference yet.
    # A projecting bay with four deep reveals and a vertical school sign.
    for j in range(s.floors):
        for dh in (.21,.32):
            ink(p,0,j*pitch+dh,z-.01,w,.048,"996c59")
    windows(p,w,z,s.floors,pitch,STONE,split=True)
    bay=6.92
    p.slab((0,h/2+.23,z-.161),(bay,h+.46,.31),"a4998f")
    for j in range(4):
        x=(j-1.5)*1.62
        for y in (1.19,3.36,5.41):
            ink(p,x,y,z-.327,1.09,1.39,IRON)
            for side in (-1,1):
                ink(p,x+side*.265,y,z-.34,.46,1.27,"5a7480" if j%2 else "938875","Window")
    p.slab((0,5.67,z-.728),(bay,2.26,.77),"d4cbc0")
    for j in range(4):
        x=(j-1.5)*1.62
        ink(p,x,5.41,z-1.124,.96,1.27,IRON)
        for side in (-1,1):
            ink(p,x+side*.24,5.41,z-1.134,.416,1.17,"849198","Window")
    for k in range(5):
        x=(k-2)*1.62
        p.slab((x,2.35,z-.768),(.39,4.7,.89),"d7d1c8","Card","9e958b")
        p.slab((x,.234,z-.768),(.424,.467,.935),"908780")
        p.slab((x,2.45,z-1.235),(.422,.061,.054),STONE)
    p.slab((0,4.55,z-1.116),(bay,.16,.254),STONE)
    p.slab((0,6.92,z-.849),(bay+.14,.23,.96),"e1d9cc")
    doors(p,z-.34)
    plate=book.part("Plate_"+s.id,(0,2.34,z-1.274),parent=p)
    plate.slab((0,0,0),(.402,3.43,.08),"632e28","Book","381e1e")
    for k in (-1,1):
        for j in range(3):
            p.slab((k*1.62,1.55+j*.302,z-1.24),(.312,.249,.061),"b38751")
        x=k*2.69
        p.rod((x,.05,z-1.43),(x,.421,z-1.43),.178,"805443",n=8,top=.256)
        p.oval((x,.686,z-1.43),.388,.417,.356,"49684b",n=10)


# In the Third Hall row and statistics entrance the front wall is z=0, with the court at z<0.
# Keep the older, separate Stats site on the generic model above.
FRAME="29343d"
ALLOY="b5b8b3"


def glass(p,x,y,z,w,h,n,key,vent=False):
    """Dark reveals, narrow sash, upper transom and occasional awning window."""
    p.slab((x,y,z+.083),(w,h,.166),FRAME,"Card","817664")
    pane=(w-.052)/n
    for k in range(n):
        u=x+(k-(n-1)/2)*pane
        c=("52768a","7694a2","435e70","8c9389","546e78")[(key+k*7)%5]
        ink(p,u,y-.124*h,z-.008,pane-.041,h*.693,c,"Window")
        ink(p,u,y+.363*h,z-.009,pane-.041,h*.194,"96a7a9","Window")
        ink(p,u,y+.231*h,z-.012,pane-.048,.021,"c3c5bb")
        if (key+k)%7==0:
            for i in range(3):
                ink(p,u+pane*(.173+i*.059),y-.124*h,z-.016,pane*.04,h*.677,"c2ad88")
        if vent and k==n-1:
            p.local((u,y+.206*h,z-.021),(17,0,0))
            p.slab((0,-.318*h,0),(pane-.012,.656*h,.048),FRAME)
            ink(p,0,-.318*h,-.028,pane-.084,.6*h,"8db2c5","Window")
            p.local()


def doorway(p,x,z,w,bottom,top):
    h=top-bottom
    y=(top+bottom)*.5
    p.slab((x,y,z),(w,h,.144),"182831")
    for j in range(4):
        u=x+(j-1.5)*w/4
        ink(p,u,y,z-.079,w*.25-.037,h-.07,("3e5d65","233c40","294246","52717a")[j],"Window")
        for a in (0,.08,.14):
            ink(p,u,y+a,z-.091,w*.25-.047,.024,"95a19a")
        if j in (1,2):
            handle=x+(j-1.5)*.192
            p.rod((handle,y-.275,z-.154),(handle,y+.264,z-.154),.016,ALLOY,n=6)
            for r in (-1,1):
                p.slab((handle,y+r*.24,z-.118),(.038,.035,.092),ALLOY)


def steps(p,w,z):
    for k in range(3):
        d=1.21-k*.236
        p.slab((0,.087+k*.089,z-d/2),(w,.091,d),"b3aaa0","Kraft","837b76")
        p.slab((0,.129+k*.089,z-d+.016),(w,.012,.042),"e9e5db")


def railing(p,start,end,z,base,rise):
    n=max(2,round((end-start)/.79))
    for k in range(n+1):
        x=start+k*(end-start)/n
        y=base+k*rise/n
        p.rod((x,y,z),(x,y+.644,z),.024,"858989",n=6)
    for h in (.126,.298,.47,.66):
        p.rod((start,base+h,z),(end,base+rise+h,z),.026 if h>.6 else .014,ALLOY,n=6)


def tree(p,x,z,rng,scale=1):
    """Split trunks and clusters of folded leaves above eye level."""
    p.local((x,.038,z),scale=(scale,)*3)
    p.rod((0,0,0),(.132,3.35,.08),.15,"685342","Kraft",n=9,top=.081)
    for i in range(8):
        dx,dz=cos(2.4*i),sin(2.4*i)
        fork=(dx*.668,2.84+i*.249,dz*.682)
        tip=(dx*1.34,fork[1]+.717,dz*1.24)
        p.rod((.074,1.65+i*.192,.055),fork,.06,"655440",n=6,top=.043)
        p.rod(fork,tip,.042,"79624c",n=5,top=.022)
        crown(p,*tip,1.02,("51743f","548449","62883e","83a949")[i%4],rng)
        crown(p,fork[0],fork[1]+.624,fork[2],.835,"688d42",rng)
    crown(p,0,5.36,0,1.28,"91b556",rng)
    p.local()


def hedge(p,x,z,w,color,rng):
    p.slab((x,.212,z),(w,.383,.48),color,"Leaf","564931")
    n=round(w/.32)
    for k in range(n):
        crown(p,x+w*((k+.5)/n-.5),.396,z+rng.uniform(-.08,.08),.242,color,rng)


def frontage(p,w):
    # Paving joints stop at the edge of the footpath.
    p.slab((0,.05,-1.044),(w,.033,2.1),"cdc4af","Kraft")
    for i in range(-int(w/2),int(w/2)+1):
        p.slab((i,.068,-1.05),(.014,.002,2.08),"b5ac9c")
    for i in range(1,4):
        p.slab((0,.068,-i*.523),(w,.002,.015),"b5ac9c")


def classroom_row(p,w,y,k):
    """Ribbon windows flank the central glazed stair."""
    for hand in (-1,1):
        for i in range(3):
            x=hand*(2.34+i*1.735)
            glass(p,x,y,0,1.538,1.365,4,k*2+i+hand,(k+i+hand)%4==0)
            for h in (.707,.332):
                p.slab((x,y+h,-.061),(1.624,.059,.218),"f1ebe0","Card","beb4a5")
        glass(p,hand*(w*.5-.485),y,.018,.57,1.28,1,k,vent=k%2==1)
    if k==0:return
    glass(p,0,y-.027,.031,2.833,1.939,3,k*4,vent=k==3)
    for j in range(-10,11):
        ink(p,j*.13,y-.782,-.024,.016,.34,"828e93")
    p.slab((0,y-.609,-.028),(2.783,.033,.047),ALLOY)


def third_rear(book,s,p):
    """The fitness centre side also has a door, but no nameboard."""
    q=book.part(s.id+"RearDoor",(0,0,s.d/2),(0,180,0),parent=p)
    # A short apron joins the continuous path along the rear of all three bays.
    frontage(q,3.96)
    doorway(q,0,-.113,2.38,.296,2.015)
    steps(q,2.81,-.194)
    for hand in (-1,1):
        q.slab((hand*1.29,1.115,-.136),(.18,2.23,.27),STONE,"Card","bbae94")
        q.slab((hand*1.358,.207,-.747),(.157,.405,1.351),"beb6a8")
        q.slab((hand*1.358,.425,-.747),(.186,.058,1.398),STONE)
        q.rod((hand*1.213,2.175,-1.059),(hand*1.213,2.702,-.078),.027,ALLOY,n=8)
    q.slab((0,2.155,-.634),(3.17,.128,1.29),STONE,"Card","ab9b87")
    q.slab((0,2.218,-.634),(3.224,.037,1.331),"8b938c")
    q.slab((0,2.062,-.59),(.803,.067,.174),"fff0c6","Window")


def south_bar(book,s,p,z):
    """Aligned stair, independent lintel and smaller, recessed door canopy."""
    computing=s.id=="Computing"
    q=book.part(s.id+"Entrance",(0,0,z),parent=p)
    w=s.w
    rng=Random(516 if computing else 1912)
    frontage(q,w)
    for k in range(s.floors):
        classroom_row(q,w,1.474+2.22*k,k)
    # Pale horizontal shading shelves stand proud of the dark window frames.
    for i in range(1,2*s.floors):
        yy=i*1.11+.185
        for j in (-1,1):
            ink(q,j*(w/2-.284),yy,-.008,.541,.012,"aa9177")
    q.slab((0,1.119,-.047),(3.23,2.237,.163),"ece9df")
    doorway(q,0,-.129,2.645,.30,2.014)
    q.slab((0,2.148,-.653),(3.48,.214,1.308),"fbf7ec" if computing else "f3d79d","Card","beb497")
    q.disc((0,2.028,-.848),.123,.032,"ffefba",n=12)
    steps(q,2.981,-.17)
    for side in (-1,1):
        x=side*4.07
        book.block((x,0,z-1.621),.49,.506,2.788,parent=p)
        q.slab((x,1.419,-1.621),(.49,2.836,.506),"e1cfb1","Kraft","bfad91")
        for i in range(1,10):
            ink(q,x,.268*i,-1.876,.491,.011,"b4a588")
    q.slab((0,2.782,-1.536),(9.29,.126,.831),"eee8db","Card","b1aa9b")
    # The two public photographs show different lettering on adjacent wings.
    plate=book.part("Plate_"+s.id,(0,3.011,z-1.936),parent=p)
    plate.slab((0,0,0),(9.472,.678,.144),"f6f9f8" if computing else "fff7e4","Card","ded6c7")
    q.slab((0,2.661,-1.885),(9.447,.031,.138),"998f81")
    if computing:
        # Return rail on the left, beside the low retaining wall and steps.
        q.slab((-2.817,.181,-1.525),(2.495,.34,.184),"e2d4bb")
        q.slab((2.817,.181,-1.525),(2.495,.34,.184),"e2d4bb")
        q.slab((-2.712,.243,-.75),(2.404,.132,1.334),"bfad96")
        railing(q,-4.014,-1.535,-1.45,.288,0)
        railing(q,-4.014,-1.535,-.449,.288,0)
        book.block((-2.813,0,z-1.493),2.48,.185,.987,parent=p)
        book.block((2.813,0,z-1.493),2.48,.185,.35,parent=p)
        for j in range(4):
            q.slab((-2.921,.362+.13*j,-.667),(1.756,.086,.341),"9d3037","Kraft","783439")
        for side in (-1,1):
            for j in range(3):
                crown(q,side*(5.14+j*.955),.506,-.65,.532,"689446",rng)
        tree(q,-5.794,-2.324,rng,1.105)
        tree(q,6.315,-1.09,rng,.987)
        welcome_sign(book,s,p,z)
    elif s.id=="InfoMgmt":
        parked_bikes(book,s,p,z)
        for side in (-1,1):
            hedge(q,side*3.479,-3.06,3.282 if side==1 else 2.26,"813d39",rng)
        tree(q,-6.551,-.777,rng,.946)
        tree(q,6.441,-2.337,rng,1.119)
    else:
        for side in (-1,1):
            q.slab((side*1.877,1.059,-.193),(.438,1.417,.112),"164e62")
            for i in range(6):
                ink(q,side*1.877,1.52-i*.153,-.255,.315,.036,"e3e1cd")
            hedge(q,side*4.892,-.62,2.153,"648047",rng)
        tree(q,-6.61,-2.302,rng,1.13)


def welcome_sign(book,s,p,z):
    # A removable welcome-day installation. The base and the heart are
    # modeled; the college name and initials use the game's own printed font.
    q=book.part("ScaiWelcome",(-4.883,0,z-6.02),parent=p)
    q.cut([(-1.89,.052),(1.89,.052),(1.793,.483),(-1.793,.483)],-.298,.584,
          "1e54a1","Card","193d83")
    q.slab((0,.703,-.047),(3.21,.451,.137),"fffdf4")
    heart=[(0,-.251),(-.212,-.049),(-.279,.096),(-.259,.216),(-.156,.267),
           (-.072,.257),(0,.193),(.072,.257),(.156,.267),(.259,.216),
           (.279,.096),(.212,-.049)]
    q.cut([(x-.899,y+1.214) for x,y in heart],-.09,.124,"da2737","Card","9a2734")
    book.block((-4.883,0,z-6.02),3.78,.584,1.49,parent=p)


def parked_bikes(book,s,p,z):
    # Share a single bicycle mesh across both sides of the main entrance.
    model=None
    for i,x in enumerate((-3.393,-2.73,-2.145,2.071,2.792,3.456,4.863,5.493)):
        at=(x,.076,z-.827-.074*(i%3))
        rot=(0,-65+i%4*8+(180 if i%3==2 else 0),0)
        name=f"InfoCycle{i}"
        if model:
            book.link(model,name,at,rot,p)
            continue
        model=q=book.part(name,at,rot,parent=p)
        bicycle(q)


def bicycle(q):
    for j in (-1,1):
        q.local((j*.421,.249,.018),(90,0,0))
        q.ring((0,0,0),.248,.034,.038,"272931",n=18)
        q.ring((0,-.008,0),.217,.015,.021,"adb7b3",n=18)
        for k in range(5):
            x1,z1=.215*cos(k*pi/5),.215*sin(k*pi/5)
            q.beam((-x1,0,-z1),(x1,0,z1),.01,ALLOY)
    q.local()
    q.stroke([(-.421,.252,0),(-.14,.59,0),(-.019,.244,0),(-.421,.252,0)],
             .037,IRON)
    q.stroke([(-.022,.244,0),(.297,.52,0),(.421,.249,0)],.04,"467989")
    q.stroke([(-.14,.59,0),(.32,.647,0),(.297,.52,0)],.038,IRON)
    q.slab((-.155,.647,0),(.207,.048,.133),"28262b")
    q.slab((.318,.743,0),(.029,.206,.038),ALLOY)
    q.slab((.318,.844,0),(.035,.034,.389),IRON)
    q.slab((.466,.61,0),(.221,.153,.279),"535553","Card",IRON)
    q.slab((.466,.692,0),(.187,.014,.244),"292f39")


def paired_lights(p,x,y,z,i):
    for side in (-1,1):
        u=x+side*.299
        glass(p,u,y,z,.489,1.29,1,i+side,vent=(i+side)%9==0)
        p.slab((u,y-.652,z-.012),(.54,.035,.096),"cecbc2")


def statistics(book,s,p,z):
    # Four tall openings with the tablet on the shared centre pier. The
    # gable and its attic light are visible head-on, foreshortened from west.
    q=book.part("DataScienceArcade",(0,0,z),parent=p)
    w=s.w
    rng=Random(706)
    frontage(q,w)
    for side in (-1,1):
        for i in range(4):
            x=side*(4.633+2.168*i)
            for k in range(s.floors):
                paired_lights(q,x,1.29+2.019*k,.012,i+3*k)
        for i in range(3):
            x=side*(w/2+3.53)/2
            for offset in (.11,.208):
                ink(q,x,2.02*(i+1)+offset,-.012,w/2-3.53,.052,"a97966")
        # Slim drainpipes at the transition from the wings.
        q.rod((side*3.641,.06,-.119),(side*3.641,6.42,-.119),.041,ALLOY,n=7)
    for i in range(4):
        x=(i-1.5)*1.621
        q.slab((x,2.23,-.119),(1.67,4.443,.304),"897e76","Kraft")
        paired_lights(q,x,3.409,-.287,i)
        q.slab((x,2.172,-.417),(1.61,.462,.596),"ada29a","Kraft","887970")
        if i in (1,2):
            doorway(q,x,-.323,1.225,.305,1.968)
        else:
            paired_lights(q,x,1.141,-.305,i+3)
        for u in (-.616,.616):
            q.slab((x+u,2.379,-.819),(.058,4.403,.76),"827771","Kraft")
        q.slab((x,4.412,-.887),(1.246,.072,.552),"73675e")
    for i in range(5):
        x=(i-2)*1.621
        q.slab((x,2.314,-.756),(.456,4.63,.976),"c9c2b8","Kraft","9e948c")
        book.block((x,0,z-.756),.456,.976,4.63,parent=p)
        for j in range(4):
            q.slab((x,.162+.266*j,-.756),(.468,.249,.99),"8c8278")
        for j in range(15):
            ink(q,x,1.145+.224*j,-1.247,.454,.012,"a9a498")
    q.slab((0,5.742,-.744),(6.942,2.484,.996),"d2cbc1","Kraft","a09284")
    q.slab((0,4.506,-1.265),(6.986,.113,.122),"e2dcd0","Kraft","a49287")
    for i in range(4):
        paired_lights(q,(i-1.5)*1.621,5.673,-1.267,7+i)
    q.cut([(-3.463,6.946),(0,8.379),(3.463,6.946)],-1.242,2.607,"cec7bc","Card","9c9183")
    for side in (-1,1):
        q.beam((0,8.403,.035),(side*3.46,6.967,.035),.164,"988d84","Kraft",depth=2.857)
        q.beam((0,8.453,-1.409),(side*3.46,7.017,-1.409),.049,"ded4c1")
    glass(q,0,7.319,-1.27,.527,.666,2,0)
    plate=book.part("Plate_DataScience",(0,2.331,z-1.305),parent=p)
    plate.slab((0,0,0),(.427,3.177,.094),"582c27","Book","382322")
    for side in (-1,1):
        for j in range(3):
            x=side*1.621
            y=1.6+j*.326
            q.slab((x,y,-1.284),(.345,.302,.048),"c69b69","Card","93663d")
            for dy in (-.029,.028):
                ink(q,x,y+dy,-1.314,.248,.014,"704934")
        x=side*2.63
        q.rod((x,.11,-1.656),(x,.483,-1.656),.193,"684333",n=10,top=.25)
        q.disc((x,.487,-1.656),.275,.062,"89614a",n=10)
        crown(q,x,.719,-1.656,.39,"52733d",rng)
        tree(q,side*6.185,-1.859,rng,1.119)
    steps(q,6.915,-1.208)
    q.cut([(-7.25,.063),(-3.407,.063),(-3.407,.311)],-2.223,.93,"beb7ae")
    for a in (-1.36,-2.207):
        railing(q,-7.22,-3.43,a,.08,.227)
    book.block((-5.33,0,z-2.207),3.81,.068,.941,parent=p)
    hedge(q,6.252,-.623,4.8,"526937",rng)

