"""Wuchuan Road. The same paper stock, coordinates and colliders as sufe.py."""
from craft import CREAM, NAVY

LIME, SAND = "faf7ed", "c9bca9"
STEEL, MINT, OXIDE = "29646a", "63b5ac", "a7322e"


def court(p,w,d):
    # Long axis across the hall, seen from both the south door and the end line.
    p.slab((0,.082,0),(w,.122,d),"236d64","Kraft")
    p.slab((0,.15,0),(11.85,.035,5.81),"399387")
    for z in (-2.46,-2.09,0,2.09,2.46):
        for side in (-1,1):
            length=3.76 if z==0 else 5.4
            p.slab((side*(5.4-length/2),.176,z),(length,.012,.046),CREAM)
    for x in (-5.4,-4.74,-1.64,1.64,4.74,5.4):
        p.slab((x,.179,0),(.047,.012,4.98),CREAM)
    for side in (-1,1):
        p.slab((0,.249,side*2.76),(.49,.13,.29),"dca833")
        p.slab((0,.86,side*2.76),(.065,1.36,.075),"efb641")
        p.slab((0,.37,side*2.76),(.146,.31,.164),OXIDE)
    for j in range(37):
        p.slab((0,1.158,(j-18)*.15),(.014,.58,.014),NAVY)
    for j in range(5):
        p.slab((0,.89+.121*j,0),(.018,.018,5.49),NAVY)
    p.slab((0,1.474,0),(.038,.058,5.58),CREAM)


def workshop(book,s,p):
    w,d=s.w,s.d
    z=-d/2
    book.block((0,0,0),w,d,6.87,parent=p)
    court(p,w,d)
    for end in (-1,1):
        x=end*(w*.5-.124)
        p.slab((x,2.66,0),(.241,5.32,d),LIME)
        p.local((x,0,0),(0,90,0))
        p.cut([(z,5.28),(-z,5.28),(0,6.85)],-.118,.236,"bed9cd")
        p.local()
        p.slab((x-end*.145,1.338,0),(.093,2.66,d),STEEL)
        for j in range(-2,3):
            p.slab((x,4.21,j*1.43),(.32,1.47,1.24),"94c7c4","Window")
            p.slab((x,4.21,j*1.43),(.35,1.49,.075),LIME)
        p.slab((x-end*.2,2.39,0),(.166,.25,d),MINT)
        p.slab((x-end*.217,.56,0),(.27,.56,d-.78),"965542")
        # Gusset and diagonal bracing at both ends.
        p.beam((x,5.2,z),(x,6.79,0),.17,OXIDE)
        p.beam((x,5.2,-z),(x,6.79,0),.17,OXIDE)
    # A pair of courtside benches at the back wall.
    for x in (-3.08,3.08):
        for j in range(3):
            p.slab((x,.542,-z-.52-j*.114),(3.1,.088,.104),"cb8151","Kraft")
        for side in (-1,1):
            p.slab((x+side*1.214,.323,-z-.63),(.116,.362,.371),NAVY)
    for j in range(7):
        x=(j-3)*(w-.36)/6
        for side in (-1,1):
            if side<0 and j==3:
                p.slab((x,4.48,side*(d/2-.15)),(.276,1.76,.339),MINT)
            else:
                p.slab((x,2.69,side*(d/2-.15)),(.276,5.38,.339),MINT,"Card",STEEL)
                p.slab((x,1.02,side*(d/2-.15)),(.336,2.04,.389),STEEL)
            p.beam((x,5.14,side*d/2),(x,6.7,0),.14,OXIDE)
            p.beam((x,5.14,side*d*.36),(x,6.64,0),.081,OXIDE)
            p.beam((x,5.14,0),(x,6.05,side*d*.192),.08,OXIDE)
        p.beam((x,5.14,z),(x,5.14,-z),.145,OXIDE)
        p.slab((x,5.82,0),(.111,1.51,.104),OXIDE)
        p.slab((x,4.91,0),(.048,.49,.048),STEEL)
        p.slab((x,4.64,0),(.229,.082,1.14),"fff2bc")
    for side in (-1,1):
        p.beam((0,5.27,side*(d*.5+.34)),(0,6.88,0),
               .173,"778b8a","Kraft",depth=w*1.02,normal=(1,0,0))
        p.slab((0,5.22,side*(d/2+.34)),(w+.53,.231,.18),STEEL)
        p.slab((0,3.736,side*d/2),(w,.294,.26),MINT)
        p.slab((0,4.88,side*(d/2-.238)),(w,.064,.104),LIME)
        for j in range(6):
            x=(j-2.5)*(w-.36)/6
            p.slab((x,4.49,side*(d/2-.18)),(2.13,1.184,.09),"93bfbe","Window")
            for i in (-1,0,1):
                p.slab((x+i*.549,4.49,side*(d/2-.22)),(.048,1.18,.203),LIME)
            if side<0 and 1<=j<=4:continue
            p.slab((x,1.829,side*(d/2-.045)),(2.03,3.658,.132),LIME)
            p.slab((x,.466,side*d/2),(2.12,.882,.197),"925548")
            p.slab((x,2.27,side*d/2),(1.716,2.512,.193),"53908f","Window")
            for i in range(-4,5):
                p.slab((x+i*.186,2.47,side*(d/2-.263)),(.165,2.21,.164),
                       "96344a" if i%2 else "782638")
    for side in (-1,1):
        p.slab((side*4.03,1.83,z-.146),(1.292,3.62,.168),"337879","Kraft")
        for j in range(6):
            p.slab((side*(3.501+.207*j),1.83,z-.242),(.065,3.62,.061),MINT)
    # Folded sliding doors and the enamel nameplate.
    board=book.part("Plate_"+s.id,(0,3.89,z-.254),parent=p)
    board.slab((0,0,0),(3.66,.837,.117),"1d5659","Kraft",MINT)


def sawtooth(book,s,p):
    w,d=s.w,s.d
    z=-d/2
    book.block((0,0,0),w,d,6.17,parent=p)
    p.slab((0,2.19,0),(w,4.38,d),"b77359","Kraft","a45b48")
    p.slab((0,4.35,z-.14),(w+.19,.18,.27),LIME)
    for j in range(4):
        a=w*(j/4-.5)
        b=a+w/4
        p.cut([(a,4.38),(b,4.38),(b,6.07)],z,d,"c98465","Kraft","924c39")
        p.beam((a-.12,4.418,0),(b+.116,6.172,0),.153,"688c8a",depth=d+.56)
        p.slab((b+.017,5.34,0),(.053,1.316,d-.42),"7fb9bc","Window")
        for i in range(-4,5):
            p.slab((b+.066,5.34,i*(d-.49)/9),(.088,1.31,.088),LIME)
        p.slab((b-.76,4.957,z-.04),(.988,.555,.11),STEEL)
        for i in range(4):
            p.slab((b-.76,4.76+.129*i,z-.13),(1.02,.053,.158),"b5c6b9")
    for yaw in (0,90,180,270):
        p.local((0,0,0),(0,yaw,0))
        size,front,n=(d,-w/2,5) if yaw%180 else (w,z,9)
        p.slab((0,.248,front),(size,.496,.241),SAND)
        for i in range(n):
            x=size*((i+.5)/n-.5)
            if yaw==0 and abs(x)<3:continue
            p.slab((x,2.48,front),(1.69,2.77,.138),"63918f","Window")
            for j in (-1,0,1):
                p.slab((x+j*.425,2.48,front-.078),(.054,2.78,.072),STEEL)
                p.slab((x,2.48+j*.718,front-.078),(1.71,.066,.073),STEEL)
            p.slab((x,1.061,front-.083),(1.891,.131,.29),LIME)
    p.local()
    p.slab((0,1.51,z-.14),(6.07,3.02,.371),STEEL)
    for j in range(-4,5):
        p.slab((j*.64,1.432,z-.39),(.563,2.86,.149),"416f70" if abs(j)<2 else "6e9d9c","Window")
    p.slab((0,2.86,z-.85),(7.17,.157,1.85),LIME,"Card",SAND)
    for side in [-1,1]:
        p.beam((side*2.813,3.712,z),(side*2.813,2.92,z-1.56),.068,STEEL)
    board=book.part("Plate_"+s.id,(0,3.69,z-.145),parent=p)
    board.slab((0,0,0),(4.27,.92,.295),"8a332d","Book")

