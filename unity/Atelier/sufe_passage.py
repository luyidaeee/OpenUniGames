"""Wuchuan pedestrian connection. Both landings keep normal surface collision.
The gallery is a separate, cutaway interior viewed in first person.
"""
from random import Random
from sufe_dorm27 import canopy, EXIT_W, EXIT_D
from sufe_colleges import tree, hedge
from sufe_plan import WEST_ENTRY, WEST_YAW

FRAME="344559"
PAVING="dad8ce"
TREAD="e1b452"


def west(book):
    x,z=WEST_ENTRY
    q=book.part("WuchuanWest",(x,0,z),(0,WEST_YAW,0))
    canopy(q)
    book.block((0,0,0),EXIT_W,EXIT_D,3.76,parent=q)
    # Granite wing wall, parcel cabinets and a yellow striped group of bollards.
    q.slab((0,.045,-6.28),(8.972,.045,2.677),"bdbbb1","Kraft")
    for j in range(-5,6):
        q.slab((j*.793,.069,-6.28),(.012,.004,2.676),"999995")
    for i in range(2):
        q.slab((0,.069,-5.667-i*.914),(8.958,.004,.014),"999995")
    for k in (-1,1):
        q.slab((k*3.311,.586,-.96),(2.28,1.015,.21),"a7a69e","Kraft")
        q.slab((k*3.311,1.109,-.96),(2.29,.061,.25),"e7e1d1")
        book.block((k*3.311,0,-.96),2.29,.26,1.15,parent=q)
    for i in range(4):
        u=-4.185+i*.548
        q.slab((u,.558,-1.414),(.538,.978,.641),"9da1a0","Card","757d83")
        for j in range(2):
            q.slab((u,.337+j*.434,-1.741),(.49,.405,.026),"bec1b9")
            q.slab((u,.428+j*.434,-1.76),(.126,.047,.019),FRAME)
        q.slab((u,.935,-1.766),(.403,.104,.017),"d49836" if i%2 else "488585")
    book.block((-3.36,0,-1.414),2.183,.74,1.08,parent=q)
    for i in range(7):
        a=-1.978-i*.676
        q.rod((3.71,.076,a),(3.71,.715,a),.081,"4f6478",n=9)
        for y in (.486,.624):
            q.rod((3.71,y,a),(3.71,y+.044,a),.083,"fdc343",n=9)
    book.block((3.71,0,-4.006),.172,4.21,.73,parent=q)
    for i in range(9):
        for j in range(-2,3):
            q.slab((j*.099,.093,-3.427-i*.451),(.048,.016,.403),"dfbd73")
    for k in (-1,1):
        hedge(q,k*3.516,.188,2.389,"5c8049",Random(2026+k))
        tree(q,k*4.13,1.348,Random(19+k),1.066)
        book.block((k*3.516,0,.188),2.39,.51,.56,parent=q)
        book.block((k*4.13,0,1.348),.4,.4,3.4,parent=q)

def gallery(book):
    # +Z leads from Guoding to Wuchuan. Camera height follows the shallow
    # stairs at each end. This cutaway never contributes outdoor colliders.
    p=book.part("WuchuanGallery",(0,-76,0))
    box=p.slab
    # Longitudinal ducts, exposed conduits and cable hangers.
    box((0,3.89,24),(6.4,.16,48),"909f9f")
    box((0,3.62,24),(1.11,.36,48),"b8c5c7")
    for k in (-1,1):
        box((k*3.12,1.91,24),(.18,3.88,48),"bfcac6")
        box((k*2.995,.154,24),(.121,.302,48),"495961")
        box((k*2.994,2.84,24),(.118,.423,48),"d1dad7")
        for y in (.311,2.598):
            box((k*2.95,y,24),(.118,.052,48),"e8f4f0")
        for x,y,r,c in [(.789,3.46,.087,"667d83"),(1.019,3.534,.061,"884742"),
                        (1.263,3.595,.121,"849699"),(2.418,3.541,.081,"697c86"),
                        (2.579,3.6,.055,"b6c1ba")]:
            p.rod((k*x,y,-.09),(k*x,y,48.09),r,c,n=10)
        box((k*1.887,3.631,24),(.498,.254,48),"bcc8c8")
        for j in range(12):
            z=j*4+2
            # Shared position-based UVs on a 4 x 6 atlas of campus prints.
            box((k*2.998,1.45,z),(.085,2.294,3.98),"374b56")
            p.face([(k*2.948,y,z+t) for y,t in
                    [(.352,-1.941),(2.548,-1.941),(2.548,1.941),(.352,1.941)]],"fffffb")
            for dx in (-.23,.23):
                box((k*1.887+dx,3.462,z),(.036,.099,1.26),"869b9c")
            box((k*1.887,3.397,z),(.438,.079,1.222),"fcfff0")
            for x in (.855,2.349):
                box((k*x,3.599,z-1.73),(.035,.445,.045),FRAME)
            box((k*1.552,3.355,z-1.73),(2.137,.042,.057),"596e70")
            box((k*.81,3.441,z+.653),(.273,.25,.112),"81989c")
    box((0,-.091,24),(6.23,.182,48.016),"b3b2ac")
    for j in range(60):
        for i in range(-2,3):
            box((i*.092,.008,j*.8+.399),(.048,.015,.719),"c9b47e")
    for z in (3,24,45):
        box((0,2.899,z),(3.899,.562,.148),"1c3143")
        box((0,2.639,z),(3.881,.027,.165),"d6b269")
        for k in (-1,1):
            box((k*1.259,3.282,z),(.034,.347,.044),FRAME)
            box((k*1.64,2.91,z),(.338,.32,.158),"c19956")
    # Descend and climb through the light wells. Split rails leave the
    # centre of each flight unobstructed.
    for end in (0,1):
        p.local((0,0,end*48),(0,180*end,0))
        box((0,3.63,-6.11),(6.25,5.385,.15),"fffae5")
        box((0,5.835,-3.113),(6.27,.131,6.152),"dddeda")
        for k in (-1,1):
            box((k*2.989,2.956,-3.02),(.208,5.932,6.11),"abb8b7")
            for i in range(13):
                box((k*2.127,1.625+i*.162,-.184-i*.349),(.076,.163,.353),"c6cecb")
            for x in (1.902,2.721):
                p.rod((k*x,1.016,0),(k*x,3.175,-4.493),.053,FRAME,n=9)
                for i in range(5):
                    p.rod((k*x,.104+i*.524,-.12-i*1.041),(k*x,1.026+i*.504,-.12-i*1.041),
                          .026,"7a888c",n=7)
        for i in range(14):
            h=(i+1)*.16
            box((0,h/2,-.16-i*.321),(5.88,h,.322),"b2bab6")
            box((0,h+.008,-.046-i*.321),(5.845,.015,.049),TREAD)
        box((0,1.115,-5.25),(5.899,2.24,1.536),"dcdacf")
        box((0,4.892,-.02),(6.23,2.193,.13),"81929a")

