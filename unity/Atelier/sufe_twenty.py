"""Residence 20, its lawn and the west ribs of the new gym.
18 storeys from the university's handover notice, in game units. The
window art uses 15 middle rows, not room identifiers. -Z faces the lawn.
"""
from math import sin,cos,pi
from random import Random
from sufe_colleges import bicycle, hedge
from sufe_yingxian import ink

WALL="e1c5a7"
END="c6a98b"
RUST="994835"
IRON="343a44"
PITCH=1.122
LOBBY=2.63
COLS,ROWS=20,15


def palms(p,x,z,rng,k):
    p.local((x,.052,z),scale=(k,k,k))
    p.rod((0,0,0),(.065,3.65,0),.153,"62473c",n=8,top=.122)
    for i in range(8):
        p.rod((.05,2.16+i*.19,0),(.05,2.24+i*.19,0),.155,"866149",n=8,top=.128)
    for i in range(15):
        a=i*2.4
        u,v=cos(a),sin(a)
        size=rng.uniform(1.33,1.986) if i>4 else rng.uniform(.92,1.51)
        rise=rng.uniform(.17,.93) if i>4 else 1.22
        def frond(t,w=0):
            return (.05+u*size*t-v*w,3.52+rise*t+1.86*t*(1-t)-.61*t*t-abs(w)*.64,v*size*t+u*w)
        green=("396452","365843","568352","638147")[i%4]
        p.stroke([frond(j/4) for j in range(5)],.047,"63754a")
        for j in range(6):
            t=.09+j*.138
            for side in (-1,1):
                p.face([frond(t),frond(t+.131),frond(t+.213,side*.179),
                        frond(t+.16,side*(.32-.12*t))],green,"Leaf")
    p.local()


def lawn(book,s,p,z):
    # The front walk stays clear. The diagonal walk to the sports hall
    # cuts across the east edge of the lawn.
    q=book.part("TwentyLawn",(0,0,z),parent=p)
    rng=Random(2015)
    for x,v,k in [(-14.5,-6.1,.95),(-11.84,-5.9,1.17),(-15.9,-13.68,1.23),
                  (13.46,-4.86,1.161),(16.24,-5.4,.967),(17.92,-5.582,1.17)]:
        palms(q,x,v,rng,k)
        book.block((x,0,z+v),.373,.373,3.73*k,parent=p)
    for x in (-9.3,9.3):
        hedge(q,x,-.195,3.737,"556649",rng)
        book.block((x,0,z-.195),3.74,.51,.52,parent=p)
    for i in range(8):
        at=(-10.81+i*.603,.076,-3.496+(.117 if i%2 else 0))
        rot=(0,61.+(i%3)*11,0)
        if i==0:
            cycle=book.part("LawnCycle0",at,rot,parent=q)
            bicycle(cycle)
        else:
            book.link(cycle,"LawnCycle"+str(i),at,rot,q)
    book.block((-8.7,0,z-3.49),4.85,1.53,.96,parent=p)
    # Small pools of light along the grass. These are ankle-high folded lamps.
    for i in range(12):
        x=-14.9+2.22*i
        v=-14.34+.277*x
        q.slab((x,.29,v),(.143,.49,.143),IRON)
        q.slab((x,.578,v),(.174,.155,.174),"ffe8ab","Lamplight")
        q.slab((x,.681,v),(.217,.047,.217),IRON)
        book.block((x,0,z+v),.168,.168,.69,parent=p)
    # Low, removable graduation installation on the lawn.
    stand=book.part("SufeGraduation",(0,0,z-11.53),parent=p)
    stand.slab((0,.169,0),(5.66,.294,.665),"85362f","Book","552d33")
    for i in (-1,1):
        stand.slab((i*2.53,.477,0),(.094,.541,.192),"dec391")
        stand.slab((i*2.53,.763,0),(.118,.127,.128),"ffe997","Lamplight")
    book.block((0,0,z-11.53),5.66,.68,.982,parent=p)


def tower(book,s,p):
    w,d=s.w,s.d
    z=-d/2
    h=LOBBY+(s.floors-1)*PITCH
    book.block((0,0,0),w,d,h+.314,parent=p)
    p.slab((0,(LOBBY+h)/2,0),(w,h-LOBBY,d-.086),WALL,"Kraft",END)
    p.slab((0,h+.104,0),(w+.087,.239,d+.039),RUST,"Card","7b382c")
    p.slab((0,h+.217,0),(w-.366,.081,d-.332),"897b73")
    for k in (-1,1):
        p.slab((k*(w*.5-.24),h/2,.04),(.504,h+.641,d-.024),WALL,"Card",END)
        p.slab((k*(w*.5+.012),h/2,-.538),(.043,h+.491,.66),RUST)
        p.slab((k*(w*.5+.047),h/2,-.57),(.045,h+.57,.195),"9c7756")
        p.slab((k*6.47,h+.58,.462),(2.334,.918,2.361),END)
        p.slab((k*6.47,h+1.085,.462),(2.565,.119,2.53),"af7658")
    dx=(w-1.184)/COLS
    # The bounds of this single paper sheet define the runtime lamp grid.
    # Top/bottom full rows and the lobby are outside the interactive area.
    field=book.part("TwentyWindowField",(0,LOBBY+PITCH,z+.031),parent=p)
    ink(field,0,PITCH*ROWS/2,0,dx*COLS,PITCH*ROWS,WALL,"Kraft")
    for back in (False,True):
        q=book.part("TwentyRear" if back else "TwentyFront",rot=(0,180 if back else 0,0),parent=p)
        for i in range(10):
            x=(2*i-9)*dx
            for j in range(s.floors-1):
                y=LOBBY+PITCH*(j+.557)
                ink(q,x,y-.116,z+.007,.273*dx,.896*PITCH,"524b48")
                for level in range(4):
                    ink(q,x,y-.452+level*.205,z,.244*dx,.027,"80716b")
                for hand in (-1,1):
                    u=x+hand*dx/2
                    ink(q,u,y,z+.009,.716*dx,.532*PITCH,IRON)
                    ink(q,u,y,z+.001,.655*dx,.467*PITCH,
                        ("506071","465a6e","516473","5c6a78")[(i+j*3+hand)%4])
                    ink(q,u,y,z-.008,.023,.507*PITCH,IRON)
                    ink(q,u,y+.108,z-.009,.692*dx,.026,IRON)
                q.slab((x,y-.342,z-.014),(1.827*dx,.052,.127),"f4d6a9","Card","b1947e")
            q.slab((x,h+.171,z+.014),(.21,.577,.254),END)
    # Set the doors under the deep sandstone lintel.
    p.slab((0,LOBBY/2,.245),(w-.84,LOBBY,d-.748),"a67953")
    p.slab((0,.061,z-.286),(w,.039,1.78),"c8baa6","Kraft")
    for j in range(11):
        x=(j-5)*2.203
        if j!=5:
            ink(p,x,1.35,z+.602,1.663,1.652,IRON)
            for k in range(3):
                ink(p,x+(k-1)*.532,1.347,z+.582,.493,1.554,"465765","Window")
        for k in (-1,1):
            p.slab((x+k*.92,1.31,z+.298),(.157,LOBBY,.704),"e7c395","Card","b89265")
    p.slab((0,LOBBY-.035,z+.105),(w-.731,.231,1.106),"a26337")
    p.slab((0,1.056,z+.412),(2.432,2.126,.182),IRON)
    for k in (-1,1):
        ink(p,k*.547,1.09,z+.313,1.034,1.853,"54677a","Window")
        p.slab((k*.108,1.106,z+.235),(.037,.502,.063),"bf9c6b")
    p.slab((0,2.167,z-.176),(4.426,.149,1.284),IRON)
    plate=book.part("Plate_NorthLane",(0,2.501,z-.743),parent=p)
    plate.slab((0,0,0),(4.39,.547,.101),"245281","Book","1a3452")
    lawn(book,s,p,z)

