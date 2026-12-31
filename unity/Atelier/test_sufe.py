"""Offline contract checks for the SUFE contribution. No Unity editor or save files."""
from collections import defaultdict
from itertools import permutations
import gzip
import json
from math import sin, cos, radians, atan2, degrees, dist
from sufe_perimeter import runs, jambs
from pathlib import Path
import re
import struct
import unittest
from PIL import Image
import shapely as sh
from campus_plan import Plan, box_at, pairs

HERE=Path(__file__).resolve().parent
ASSETS=HERE.parent/"Assets"


def data(key):
    return json.loads((ASSETS/key).read_text(encoding="utf-8"))


def guid(path):
    return re.search(r"^guid: (\w+)",Path(str(path)+".meta").read_text(),re.M)[1]


def folio(name,bounds=None):
    with gzip.open(HERE/"Exports"/(name+".folio")) as f:
        def read(fmt):
            return struct.unpack("<"+fmt,f.read(struct.calcsize("<"+fmt)))
        def string():
            return f.read(read("I")[0]).decode()
        assert f.read(8)==b"FOLIO04\n"
        for i in range(read("I")[0]):
            key=string()
            parent,*pose=read("i10f")
            role=string()
            size=read("4f")
            index=read("i")[0]
            if index==i:
                count,slots=read("II")
                assert 0<count<=10_000_000 and 0<slots<=64
                if bounds is not None and key in bounds:
                    vertices=struct.iter_unpack("<fff24x", f.read(count*36))
                    bounds[key]=[(min(v),max(v)) for v in zip(*vertices)]
                else:
                    f.seek(count*36,1)
                for slot in range(slots):
                    assert (ASSETS/("Studio/Resources/Stocks/"+string()+".mat.meta")).exists()
                    n=read("I")[0]
                    assert 0<n<=count*4 and n%3==0 and max(read(str(n)+"I"))<count
            yield key,parent,pose,role,size,index
        assert not f.read()


class SufeTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.plan=Plan("Sufe")
        cls.raw=data("Campuses/Resources/SufePlan.json")

    def test_entry(self):
        catalog=data("Community/Resources/ServiceCatalogZh.json")
        service,=[s for s in catalog["services"] if s["scene"]=="Sufe"]
        self.assertTrue(service["download"])
        self.assertEqual(service["modes"],["Explore"])
        self.assertLessEqual(service["since"],catalog["revision"])
        pack=data("Community/Resources/Services/"+service["path"])
        self.assertEqual(pack["scene"],self.raw["name"])
        self.assertEqual(pack["service"],service["id"])
        self.assertEqual(pack["branch"],service["branch"])
        self.assertEqual(pack["edition"],self.raw["edition"])
        self.assertEqual(pack["sites"],[{k:s[k] for k in ("id","title","note","caption")} for s in self.raw["sites"]])
        meal,=[e for e in data("Community/Resources/SupperZh.json")["pages"] if e["scene"]=="Sufe"]
        self.assertIn(meal["stop"],self.plan.sites)
        self.assertEqual((len(meal["dishes"]),len(meal["answers"])),(2,2))
        with Image.open(ASSETS/"Campuses/Prints/SufeSeals.png") as plate:
            marks=[s for s in self.plan.sites.values() if s.note]
            self.assertEqual(plate.width*((len(marks)+4)//5),plate.height*5)
            w=plate.width//5
            for i in range(len(marks)):
                x,y=i%5*w,i//5*w
                self.assertTrue(plate.crop((x,y,x+w,y+w)).getbbox())

    def test_gate(self):
        gate=self.raw["sites"][0]
        x,z,bearing=self.raw["entry"]
        self.assertEqual((gate["id"],gate["caption"]),("Guoding","上海财经大学"))
        self.assertGreater(x,gate["x"])
        self.assertEqual(z,gate["z"])
        self.assertEqual(bearing,270)
        self.assertGreater(self.plan.edge.boundary.distance(self.plan.entry),5)
        self.assertEqual(self.raw["roads"][0]["line"],[x,z,*gate["front"]])

    def test_guoding_axis(self):
        parts=list(folio("SufeHalls"))
        halls={item[0]:item for item in parts}
        name=halls["Plate_Guoding"]
        self.assertEqual(parts[name[1]][0],"Guoding")
        self.assertGreater(name[2][0],self.plan.sites["Guoding"].w/2)
        self.assertLess(name[2][2],0)
        self.assertEqual(parts[halls["Plate_Yuheng"][1]][0],"Yuheng")
        # Test the actual exported supports, including the unmarked side lanes.
        gate=[]
        for key,parent,pose,role,size,_ in parts:
            if role=="Wall" and parts[parent][0]=="Guoding":
                gate.append(box_at(pose[0],pose[2],size[0],size[2],0))
        blocks=sh.union_all(gate)
        self.assertTrue(blocks.contains(sh.Point(name[2][0],0)))
        r=data("Campuses/Resources/CampusWalk.json")["radius"]
        for x in (-4.82,0,4.82):
            self.assertGreater(blocks.distance(sh.LineString([(x,-2),(x,2)])),r)
        gardens={item[0]:item for item in folio("SufeGardens")}
        _,_,pos,_,_,_=gardens["MirrorFountain"]
        self.assertTrue(self.plan.pools["Mirror"].contains(sh.Point(pos[0],pos[2])))
        self.assertIn("GuodingCrossing",gardens)


    def test_wuchuan(self):
        sites=self.plan.sites
        self.assertEqual(sites["Library"].floors,7)
        parts=list(folio("SufeHalls"))
        by_name={record[0]:record for record in parts}
        for key,minimum in (("Library",5.5),("Shuttle",4.5),("Stadium",4.5)):
            site=sites[key]
            plate=by_name["Plate_"+key]
            self.assertEqual(parts[plate[1]][0],key)
            self.assertLess(plate[2][2],-site.d/2)
            door=sh.Point(*site.front)
            self.assertGreater(site.outline.distance(door),minimum)
            approach=sh.LineString([site.front,site.world(0,-site.d/2)])
            for other in sites.values():
                if other.floors and other.id!=key:
                    self.assertGreater(other.outline.distance(approach),.5)
        # Both entrances face the common court, outside the opposing facade.
        for a,b in (("Library","Stadium"),("Stadium","Library")):
            self.assertLess(sites[b].outline.distance(sh.Point(*sites[a].front)),
                            sites[b].outline.distance(sites[a].outline))

    def test_three_facades(self):
        parts=list(folio("SufeHalls"))
        by_name={record[0]:record for record in parts}
        for key,children in {
            "Library":("YingxianStonework","YingxianCanopy","YingxianPaving","YingxianStone"),
            "Guoding":("GuodingEnglish","Plate_Guoding"),
            "Arts":("Plate_Arts",)
        }.items():
            for name in children:
                part=by_name[name]
                self.assertEqual(parts[part[1]][0],key)
                self.assertGreaterEqual(part[5],0)
        # Repeated vehicles must reuse the authored mesh instead of duplicating it.
        bikes=[p for p in parts if p[0].startswith(("YingxianMoped","YingxianParking"))]
        self.assertEqual(len({p[5] for p in bikes}),4)
        self.assertGreater(len(bikes),len({p[5] for p in bikes}))
        self.assertLess(by_name["Plate_Arts"][2][2],-self.plan.sites["Arts"].d*.5)
        self.assertGreater(by_name["Plate_Library"][2][1],4.7)

    def test_links(self):
        scene=ASSETS/"Scenes/Sufe.unity"
        settings=(HERE.parent/"ProjectSettings/EditorBuildSettings.asset").read_text()
        self.assertIn("path: Assets/Scenes/Sufe.unity\n    guid: "+guid(scene),settings)
        text=scene.read_text()
        for name in ["Ink","Seals"]:
            self.assertIn(guid(ASSETS/("Campuses/Prints/Sufe"+name+".png")),text)
        for name in ["SufeHalls","SufeGardens"]:
            prefab=ASSETS/("Studio/Prefabs/"+name+".prefab")
            self.assertIn(guid(prefab),text)
            self.assertTrue((HERE/("Models/"+name+".blend")).stat().st_size>0)
            art=prefab.read_text()
            self.assertIn("document: "+name,art)
            for i,(key,parent,_,role,_,link) in enumerate(folio(name)):
                self.assertIn("  m_Name: "+key+"\n",art)
                self.assertLess(parent,i)
                if link==i:
                    mesh=ASSETS/("Studio/Meshes/"+name+"/"+key+".asset")
                    self.assertTrue(mesh.is_file())
                    self.assertIn(guid(mesh),art)

    def test_teaching_court(self):
        sites=self.plan.sites
        a,b=sites["First"],sites["Second"]
        link="EastSecondFloorLink"
        bounds=dict.fromkeys((a.id,b.id,link))
        parts={t[0]:t for t in folio("SufeHalls",bounds)}
        for site in (a,b):
            self.assertEqual(site.floors,4)
            self.assertAlmostEqual(bounds[site.id][1][1],14.06,delta=.01)
            self.assertIn(site.id+"Colonnade",parts)
            self.assertTrue(9<parts["Plate_"+site.id][2][1]<10.5)
        # The long axis of the link is rotated from local X onto world Z.
        x,y,z,_,qy,_,qw,*_=parts[link][2]
        self.assertAlmostEqual(degrees(2*atan2(qy,qw)),90,places=3)
        self.assertAlmostEqual(y,3.36,places=3)
        span,vertical,across=bounds[link]
        self.assertTrue(2.8<y+vertical[0]<3.1)
        self.assertAlmostEqual(z-span[1],a.z+a.d/2,delta=.15)
        self.assertAlmostEqual(z-span[0],b.z-b.d/2,delta=.15)
        for site in (a,b):
            self.assertGreater(x+across[0],site.x-site.w/2)
            self.assertLess(x+across[1],site.x+site.w/2)
        for start,end in [(a,b),(b,sites["EastGate"])]:
            route,= [r for r in self.raw["roads"] if r["line"][:2]==start.front and r["line"][-2:]==end.front]
            self.assertEqual(route["width"],2.44)
        self.assertLess(sh.LineString(pairs(route["line"])).distance(sh.Point(x,z)),.1)

    def test_districts(self):
        sites=self.plan.sites
        parts={name:mesh for name,_,_,_,_,mesh in folio("SufeHalls")}
        dorms={"Dorm%02d"%i for i in range(1,28) if i not in (3,4,18,19,20)}
        dorms.update(("Dorm03N","Dorm03S","Dorm04N","Dorm04S","Dorm11W",
                      "Eighteen","EastYard","NorthLane"))
        self.assertEqual(dorms,{k for k,s in sites.items() if s.form=="dorm"})
        for key in dorms | {"Computing","InfoMgmt","DataScience","Stats","Languages","Public"}:
            self.assertGreaterEqual(parts[key],0)
            self.assertGreaterEqual(parts["Plate_"+key],0)
            self.assertFalse(sites[key].room)
        self.assertLess(sites["DataScience"].z,sites["Stats"].z)
        self.assertEqual(self.raw["edition"],2)

    def test_jingsi_and_green_leaf(self):
        names={r[0]:r for r in folio("SufeHalls")}
        for n in range(12,18):
            key=f"Dorm{n}"
            s=self.plan.sites[key]
            self.assertEqual((s.zone,s.floors,s.title),(2,6,f"{n}号楼"))
            self.assertEqual(names["Plate_"+key][1],names[key][5])
        self.assertEqual(self.plan.sites["FirstMeal"].zone,0)
        self.assertEqual(self.plan.sites["ThreeMeal"].zone,2)
        for key in ("JingsiGate","JingsiCourt","JingsiCat","JingsiTail","GreenLeafLane","GreenLeafSign"):
            self.assertGreaterEqual(names[key][5],0)
        self.assertEqual(len([k for k in names if k.startswith("LeafBooth")]),5)
        self.assertEqual(len({v[5] for k,v in names.items() if k.startswith("LeafShade")}),2)
        self.assertEqual(len({v[5] for k,v in names.items() if k.startswith("JingsiCycle")}),1)



    def test_passage(self):
        parts={r[0]:r for r in folio("SufeHalls")}
        from sufe_plan import WEST_ENTRY,WEST_YAW
        from sufe_dorm27 import EXIT_X,EXIT_Z
        west=parts["WuchuanWest"][2]
        east=parts["WuchuanPassage"][2]
        site=self.plan.sites["Dorm27"]
        self.assertAlmostEqual(west[0],WEST_ENTRY[0],places=4)
        self.assertAlmostEqual(west[2],WEST_ENTRY[1],places=4)
        self.assertLess(parts["WuchuanGallery"][2][1],-20)
        self.assertLess(dist((east[0],east[2]),(EXIT_X,EXIT_Z-site.d/2)),.001)
        a=radians(WEST_YAW)
        landings=[(west[0]-4.68*sin(a),west[2]-4.68*cos(a)),site.world(east[0],east[2]+4.68)]
        for door in landings:
            self.assertTrue(self.plan.land.covers(sh.Point(*door).buffer(.5)))
            self.assertLess(min(sh.Point(*door).distance(r) for r in self.plan.sidewalks),.42)
        self.assertLess(landings[0][0],landings[1][0])


    def test_lawn(self):
        s=self.plan.sites["NorthLane"]
        self.assertEqual((s.title,s.floors,s.form),("20号楼",18,"dorm"))
        self.assertGreater(self.plan.sites["NewGym"].x,s.x)
        self.assertFalse(s.room)
        parts=list(folio("SufeHalls"))
        named={r[0]:r for r in parts}
        for key in ("TwentyWindowField","TwentyFront","TwentyRear","Plate_NorthLane",
                    "SufeGraduation","TwentyLawn"):
            _,father,_,_,_,index=named[key]
            self.assertEqual(parts[father][0],s.id)
            self.assertGreaterEqual(index,0)
        self.assertLess(named["SufeGraduation"][2][2],-s.d/2-6)
        self.assertEqual(len({named["LawnCycle"+str(i)][5] for i in range(8)}),1)
        roads=sh.union_all([r.buffer(w/2) for r,w in zip(self.plan.sidewalks,self.plan.widths)])
        blocks=[]
        for _,parent,pose,role,size,_ in parts:
            if role=="Wall" and parts[parent][0]==s.id:
                wall=box_at(*s.world(pose[0],pose[2]),size[0],size[2],s.angle)
                self.assertTrue(self.plan.land.covers(wall))
                self.assertFalse(wall.intersects(roads),pose)
                self.assertGreater(wall.distance(sh.Point(s.front)),1.35)
                blocks.append(wall)
        self.assertTrue(sh.union_all(blocks).covers(sh.Point(s.world(0,-s.d/2-11.53))))


    def test_dorm27(self):
        site=self.plan.sites["Dorm27"]
        self.assertEqual(site.floors,13)
        parts=list(folio("SufeHalls"))
        named={r[0]:r for r in parts}
        for name in ["WuchuanPassage","Dorm27Lobby","Plate_Dorm27",
                     "Dorm27Face0","Dorm27Face90","Dorm27Face180","Dorm27Face270"]:
            item=named[name]
            self.assertEqual(parts[item[1]][0],site.id)
            self.assertGreaterEqual(item[5],0)
        cycles=[item for key,item in named.items() if key.startswith("PassageCycle")]
        self.assertEqual(len(cycles),12)
        self.assertEqual(len({item[5] for item in cycles}),1)
        blocks=[]
        for _,parent,pose,role,size,_ in parts:
            if role=="Wall" and parts[parent][0]==site.id:
                blocks.append(box_at(*site.world(pose[0],pose[2]),size[0],size[2],site.angle))
        portal=named["WuchuanPassage"][2]
        centre=sh.Point(*site.world(portal[0],portal[2]))
        self.assertTrue(any(b.covers(centre) for b in blocks))
        self.assertGreater(centre.distance(site.outline),4)
        # The plan extends the doorstep paving under the lobby. Only the
        # continuous road strips must stay completely clear of every wall.
        roads=sh.union_all([r.buffer(w/2) for r,w in zip(self.plan.sidewalks,self.plan.widths)])
        self.assertGreater(centre.distance(self.plan.pavement),2)
        for wall in blocks:
            self.assertTrue(self.plan.land.covers(wall))
            self.assertFalse(wall.intersects(roads))
            self.assertGreater(wall.distance(sh.Point(site.front)),1.3)


    def test_third_hall(self):
        # The two former Third Hall bays follow SIME on the same sloping axis.
        sites=self.plan.sites
        row=[sites[k] for k in ("InfoMgmt","Computing","SouthHall")]
        for a,b in zip(row,row[1:]):
            self.assertEqual((a.angle,a.d,a.floors),(b.angle,b.d,b.floors))
            self.assertLess(dist(a.world(-a.w/2,0),b.world(b.w/2,0)),.025)
            self.assertGreater(dist(a.front,b.front),a.w*.9)
            self.assertLess(a.x,b.x)
            self.assertLess(a.z,b.z)
        parts=list(folio("SufeHalls"))
        by_name={item[0]:item for item in parts}
        roads=sh.union_all([r.buffer(w/2) for r,w in zip(self.plan.sidewalks,self.plan.widths)])
        for _,parent,pose,role,size,_ in parts:
            if role!="Wall" or parts[parent][0] not in {site.id for site in row}: continue
            site=sites[parts[parent][0]]
            wall=box_at(*site.world(pose[0],pose[2]),size[0],size[2],site.angle)
            self.assertFalse(wall.intersects(roads),site.id)
        for site in row:
            # Doors and exported facades face across the road toward campus,
            # away from the fitness centre. Keep the three footprints fixed.
            dx,dz=site.front[0]-site.x,site.front[1]-site.z
            self.assertLess(dx,0)
            self.assertGreater(dz,0)
            for target in ("Track","Business"):
                t=sites[target]
                self.assertGreater(dx*(t.x-site.x)+dz*(t.z-site.z),0)
            self.assertLess(dist(site.front,site.world(0,-site.d/2-4.5)),.001)
            pose=by_name[site.id][2]
            yaw=2*atan2(pose[4],pose[6])
            reach=site.d/2+4.5
            self.assertLess(dist((-sin(yaw)*reach,-cos(yaw)*reach),(dx,dz)),.001)
            for key in ("Plate_"+site.id,site.id+"Entrance"):
                item=by_name[key]
                self.assertEqual(parts[item[1]][0],site.id)
                self.assertGreaterEqual(item[5],0)
            self.assertLess(by_name["Plate_"+site.id][2][2],-site.d/2)
            rear=by_name[site.id+"RearDoor"]
            self.assertEqual(parts[rear[1]][0],site.id)
            self.assertAlmostEqual(rear[2][2],site.d/2,places=4)
            self.assertAlmostEqual(abs(rear[2][4]),1,places=4)
            self.assertGreaterEqual(rear[5],0)
            self.assertTrue(roads.covers(sh.Point(site.world(0,site.d/2+2.85))))
            self.assertEqual([key for key in by_name if key.startswith("Plate_"+site.id)],["Plate_"+site.id])
            self.assertGreaterEqual(sum(role=="Wall" and parts[parent][0]==site.id
                                        for _,parent,_,role,_,_ in parts),3)
        self.assertEqual(parts[by_name["ScaiWelcome"][1]][0],"Computing")
        self.assertEqual(parts[by_name["DataScienceArcade"][1]][0],"DataScience")
        self.assertEqual(len({by_name["InfoCycle"+str(i)][5] for i in range(8)}),1)

    def test_perimeter(self):
        walls=sh.union_all([sh.LineString((a,b)) for a,b,_ in runs(self.plan)])
        self.assertTrue(self.plan.land.covers(walls.buffer(.21)))
        self.assertGreater(walls.distance(self.plan.pavement),.21)
        self.assertGreater(walls.distance(self.plan.beds|self.plan.sport),.21)
        for key in ("Guoding","Wuchuan","Wudong","WudongWest"):
            for tip in jambs(self.plan,key):
                self.assertLess(walls.distance(sh.Point(*tip)),.001)
            s=self.plan.sites[key]
            self.assertGreater(walls.distance(sh.LineString([s.world(0,-2),s.world(0,2)])),1.5)

    def test_walk(self):
        nodes=defaultdict(set)
        # Test the *exported* wall and gate locations against each full segment.
        blocks=[]
        fences={f"Boundary{i:03}_{name}":(a,b) for i,(a,b,name) in enumerate(runs(self.plan))}
        parts=list(folio("SufeHalls"))
        for key,parent,pose,role,extents,_ in parts:
            if not role: continue
            self.assertEqual(role,"Wall")
            origin=parts[parent]
            if origin[0].startswith("Boundary"):
                a,b=fences.pop(origin[0])
                x,_,z,_,qy,_,qw,*_=origin[2]
                yaw=degrees(2*atan2(qy,qw))
                self.assertLess(dist((x,z),((a[0]+b[0])/2,(a[1]+b[1])/2)),.0001)
                self.assertAlmostEqual(extents[0],dist(a,b)+.12,places=4)
                self.assertAlmostEqual(extents[2],.42,places=4)
                self.assertLess(dist(pose[:7],[0,0,0,0,0,0,1]),.0001)
                wall=box_at(x,z,extents[0],extents[2],yaw)
                self.assertTrue(wall.covers(sh.LineString((a,b))))
                blocks.append(wall)
                continue
            if origin[0]=="WuchuanWest":
                x,_,z,_,qy,_,qw,*_=origin[2]
                yaw=2*atan2(qy,qw)
                dx,dz=pose[0],pose[2]
                wall=box_at(x+cos(yaw)*dx+sin(yaw)*dz,z-sin(yaw)*dx+cos(yaw)*dz,
                            extents[0],extents[2],degrees(yaw))
                self.assertTrue(self.plan.land.covers(wall))
                blocks.append(wall)
                continue
            self.assertIn(origin[0],self.plan.sites)
            s=self.plan.sites[origin[0]]
            for u,v in zip((origin[2][0],origin[2][2]),(s.x,s.z)):
                self.assertAlmostEqual(u,v,places=4)
            c=cos(radians(s.angle))
            r=sin(radians(s.angle))
            x,z=pose[0],pose[2]
            blocks.append(box_at(s.x+c*x+r*z,s.z-r*x+c*z,extents[0],extents[2],s.angle))
        self.assertFalse(fences)
        walk=data("Campuses/Resources/CampusWalk.json")
        radius=walk["radius"]+walk["stride"]**2/(3*walk["radius"])
        free=(self.plan.land-sh.union_all(blocks)).buffer(-radius)
        for i,road in enumerate(self.raw["roads"]):
            points=pairs(road["line"])
            self.assertTrue(free.covers(sh.LineString(points)),f"obstruction on road {i}")
            for a,b in zip(points,points[1:]):
                self.assertNotEqual(a,b)
                nodes[a].add(b)
                nodes[b].add(a)
        found=set()
        work=[tuple(self.raw["entry"][:2])]
        while work:
            p=work.pop()
            if p not in found:
                found.add(p)
                work.extend(nodes[p]-found)
        for site in self.plan.sites.values():
            self.assertIn(tuple(site.front),found,site.id)

    def test_ledger(self):
        ledger=data("Campuses/Resources/SufeDay.json")
        events=ledger["events"]
        self.assertEqual(len(set(e["id"] for e in events)),len(events))
        self.assertTrue(all(e["id"] in self.plan.sites and e["cost"]>=0 for e in events))
        reached=set()
        for sequence in permutations(events,ledger["slots"]):
            taken=set()
            cash=ledger["cash"]
            for event in sequence:
                if event["cost"]>cash or event.get("requires") and event["requires"] not in taken:
                    break
                taken.add(event["id"])
                cash-=event["cost"]
            else:
                reached.add(next(e["title"] for e in ledger["endings"] if set(e["when"])<=taken))
        self.assertEqual(reached,{e["title"] for e in ledger["endings"]})


if __name__=="__main__":
    unittest.main()
