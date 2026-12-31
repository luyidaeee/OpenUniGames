"""Campus boundary in the compressed SUFE drawing frame. Gate openings and
cross-campus paths stay empty in both the model and the printed sheet."""
from math import atan2, degrees, dist
import shapely as sh
from sufe_plan import xy, GUODING_WALLS


def jambs(plan, key):
    s=plan.sites[key]
    if key=="Guoding":
        start,end=GUODING_WALLS[0],GUODING_WALLS[-1]
        return s.world(start[0]-start[1]/2,0),s.world(end[0]+end[1]/2,0)
    tip=s.w/2-.04
    return s.world(-tip,0),s.world(tip,0)


def borders(plan):
    """Trace the two sides of Wuchuan separately. End each chain at a jamb.
    The July 2026 red line guides setbacks, not access rights or surveyed walls.
    """
    south,north=jambs(plan,"Guoding")
    west,east=jambs(plan,"Wudong")
    library,canteen=jambs(plan,"Wuchuan")
    pool,hall=jambs(plan,"WudongWest")
    def path(a,b,*corners):
        return sh.LineString([a,*(xy(*c) for c in corners),b])
    return {
        "Guoding": path(south,east,
            (1822,552),(1871,552),(1909,644),(1750,638),(1612,619),(1612,609),(1551,607),
            (1551,621),(1494,621),(1494,658),(1389,666),(1410,693),(1399,700),
            (1378,661),(1340,679),(1324,702),(1244,732),(1327,875),(1254,907),
            (1279,996),(1245,1086)),
        "Zhengli": path(north,west,
            (1808,429),(1702,242),(1684,232),(952,234),(935,249),(958,357),
            (932,479),(1006,507),(1053,489),(1088,556),(1039,579),(1052,608),
            (872,656),(841,737),(813,806),(781,888)),
        "Wuchuan": path(canteen,pool,
            (817,655),(899,514),(880,475),(848,486),(824,439),(889,392),
            (895,355),(767,364),(520,413),(391,413),(393,541),(296,541),
            (304,557),(261,594),(215,695)),
        "Wudong": path(hall,library,(348,754),(610,842),(778,776)),
        "Culture": sh.LineString([xy(194,741),xy(179,758),xy(179,875),
                                   xy(190,879),xy(250,756)]),
    }


def runs(plan):
    crossings=plan.pavement.buffer(.61)
    corridor=sh.box(*xy(780,810),*xy(1100,350))
    for name,path in borders(plan).items():
        for a,b in zip(path.coords,list(path.coords)[1:]):
            segment=sh.LineString([a,b])
            # Only allow openings on the inward-facing stretches of Wuchuan.
            if name=="Culture" or (name in ("Wuchuan","Zhengli") and corridor.intersects(segment)):
                segment=segment-crossings
            for piece in sh.get_parts(segment):
                if piece.length>.62:
                    yield piece.coords[0],piece.coords[-1],name

def fence(book,plan):
    """One baked render mesh and a solid, continuous box per straight run."""
    corners=set()
    tips={pt for key in ("Guoding","Wudong","WudongWest","Wuchuan")
          for pt in jambs(plan,key)}
    for i,(a,b,name) in enumerate(runs(plan)):
        w=dist(a,b)
        x,z=(a[0]+b[0])/2,(a[1]+b[1])/2
        yaw=degrees(atan2(a[1]-b[1],b[0]-a[0]))
        p=book.part(f"Boundary{i:03}_{name}",(x,0,z),(0,yaw,0))
        book.block((0,0,0),w+.12,.42,1.96,parent=p)
        gateway=min(dist(pt,tip) for pt in (a,b) for tip in tips)<16
        stone="ede5d5" if gateway else "cfbfb0"
        clay="a84433" if name in ("Wudong","Wuchuan") else "984336"
        metal="304349"
        p.slab((0,.215,0),(w,.43,.31),"a49283","Kraft","817367")
        p.slab((0,.45,0),(w,.082,.38),stone,"Card","b8aa96")
        n=max(1,round(w/(3.24 if gateway else 4.06)))
        cell=w/n
        for j in range(n+1):
            u=cell*j-w/2
            terminal=j in (0,n)
            if terminal:
                at=b if j else a
                if at in corners or at in tips:continue
                corners.add(at)
            r=.51 if terminal else .39
            h=2.04 if terminal else 1.91
            p.slab((u,h*.5,0),(r,h,r),stone,"Kraft","bdaa99")
            p.slab((u,.32,0),(r+.075,.64,r+.075),"a69588")
            p.slab((u,h-.085,0),(r+.106,.113,r+.106),"faf0dc","Card","bda28c")
            p.slab((u,h+.013,0),(r+.16,.092,r+.16),clay,"Card","74372e")
            if gateway:
                p.slab((u,h+.091,0),(r+.064,.074,r+.064),"c35a41")
                for side in (-1,1):
                    p.slab((u,1.23,side*(r/2+.009)),(r*.58,.98,.034),"ccb9a0")
                    p.slab((u,1.23,side*(r/2+.029)),(r*.44,.914,.024),"fff4df")
        for j in range(n):
            u=(j+.5)*cell-w/2
            if (j==0 and a in tips) or (j==n-1 and b in tips):
                p.slab((u,1.17,0),(cell,1.52,.28),"f9efdb","Kraft","b7a692")
                for k in range(3):
                    p.slab((u,1.93+k*.065,0),(cell,.075,.49-k*.096),clay if k!=1 else "c3573d")
                for side in (-1,1):
                    p.slab((u,1.21,side*.15),(cell-.52,1.1,.04),"d3beab")
                    p.slab((u,1.21,side*.18),(cell-.64,.97,.036),"f2e6d1")
                continue
            for h in (.621,1.54,1.705):
                p.slab((u,h,0),(cell,.058,.091),metal)
            bars=max(2,round((cell-.38)/.182))
            for k in range(bars):
                t=u+((k+.5)/bars-.5)*(cell-.39)
                # Crossed paper strips keep the pickets legible at a grazing angle.
                p.face([(t-.02,.479,0),(t-.02,1.76,0),(t,1.823,0),
                        (t+.02,1.76,0),(t+.02,.479,0)],metal)
                p.face([(t,.479,-.016),(t,1.765,-.016),(t,1.765,.016),(t,.479,.016)],"45565b")
                if gateway and k%3==1:
                    p.slab((t,1.62,0),(.07,.10,.07),"b59155")

