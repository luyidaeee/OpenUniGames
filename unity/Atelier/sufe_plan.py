"""SUFE paper layout. Input units refer to a 2100-wide view of the 2023 plan, revised with the July 2026 orientation map.
Distances and facades are deliberately compressed for exploration. No source art needed.
"""
from pathlib import Path
from math import radians, sin, cos, hypot, pi
import json
import shapely as sh
from shapely.ops import nearest_points
from campus_plan import Plan, box_at, OPEN, pairs

ASSETS = Path(__file__).resolve().parents[1] / "Assets"
PLANS = ASSETS / "Campuses/Resources"
SERVICES = ASSETS / "Community/Resources"
EXPANSION = 1.8
SCALE = .18 * EXPANSION

# Local x, width, depth, height. Mesh generation and pathfinding must use
# the same footprint for the 777 entrance, including the inscription wall.
GUODING_WALLS = (
    (-7.53, 2.76, .63, 2.48),
    (-5.94, .38, .94, 3.86),
    (-3.55, .70, 1.62, 4.49),
    ( 3.55, .70, 1.62, 4.49),
    ( 6.78, 2.04, .76, 3.40),
    ( 9.90, 4.16, .61, 2.54),
)


def xy(x, y):
    return [round((x - 1050)*SCALE, 3), round((610 - y)*SCALE, 3)]


# Approximate the west canopy on the verge north-east of Fourth Canteen.
WEST_ENTRY=xy(865,383)
WEST_YAW=66


def line(points):
    return [coord for pair in points for coord in xy(*pair)]


def campus():
    # The Wuchuan crossings join the west and south pages. The hatched lots
    # and private interiors of the source map are left outside the walk.
    # Leave a verge on the street side of the perimeter, including the two
    # recesses behind the canteen and the small projection by health services.
    edge = line([(1886,432),(1886,553),(1923,653),(1600,630),(1600,615),
                 (1562,613),(1562,633),(1507,633),(1507,669),(1412,677),
                 (1428,698),(1394,716),(1371,677),(1349,687),(1333,713),
                 (1255,738),(1337,880),(1267,916),(1291,997),(1254,1103),
                 (760,912),(795,783),(611,858),(275,752),(198,903),(165,900),(168,754),(193,715),(249,587),
                 (288,554),(277,529),(379,529),(377,400),(520,400),
                 (762,351),(911,340),(914,236),(938,215),(1702,215)])
    sites = []
    def stop(key, title, zone, x, y, w, d, angle, style, floors=0, note="", front=None, caption=""):
        if abs(angle)<45: angle = -angle
        a,b = xy(x,y)
        # Preserve the authored widths of the detailed models and gate openings.
        unit=.243 if key in ("Arts","Yuheng","Library","Shuttle","Stadium") or style=="gate" else SCALE
        width, depth = round(w*unit,2),round(d*unit,2)
        if key=="Guoding":
            width,depth=12.06,1.62  # the masonry stays at pedestrian scale
        clearance={"First":3.95,"Second":3.52,"Library":5.7,"Stadium":4.6,"Shuttle":4.8,"Red":4.8,"Stats":3.9,"DataScience":4.3,"InfoMgmt":4.5,"Computing":4.5,"SouthHall":4.5}
        reach = depth/2 + clearance.get(key,2.2) if floors else 0
        r = radians(angle)
        door = xy(*front) if front else [round(a-sin(r)*reach,3),round(b-cos(r)*reach,3)]
        sites.append(dict(id=key,title=title,zone=zone,x=a,z=b,w=width,d=depth,angle=angle,
                          form=style,floors=floors,front=door,note=note,caption=caption))

    def third_hall(key,title,bay,caption=""):
        # The old sheet shows SIME next to the two Third Hall sections.
        # In July 2026 SCAI is the middle section. Each door keeps its ID.
        # Keep a tiny joint between the routing boxes. The eaves span it.
        pitch=46.5
        # The row runs SW to NE. Local -Z faces the track and Business
        # (NW), so local +X runs back toward the SW end of the row.
        slope=23
        axis=radians(slope)
        stop(key,title,2,1146+bay*pitch*cos(axis),991-bay*pitch*sin(axis),
             pitch-.05,22,180-slope,"class",5,caption=caption)

    # East. Facing west through the gate is the old library's prow.
    stop("Guoding","国定路 777 号",0,1812,514,67,9,266,"gate",caption="上海财经大学",note="沿着树影往里走。进门先遇见一池天光，池子背后停着一艘不会离岸的船。")
    stop("RoundPool","门前水池",0,1683,512,33,26,0,"pool",note="一条纸船在池里兜圈。最窄的地方，也够它调转船头。",front=(1719,512))
    stop("Yuheng","育衡楼",0,1620,511,66,69,-90,"liner",4,"抬头看楼的两翼，像一艘迎面驶来的巨轮。这里曾经是图书馆。旧借书卡的下一站，在武川路。",front=(1657,510))
    stop("Red","红瓦楼",0,1716,565,64,23,180,"red",7,"风翻过瓦脊，纸屋顶露出一道米白的切边。退到草地上，整排窗才装得进镜头。")
    stop("Arts","学生艺术中心",0,1811,586,67,39,180,"arts",2,"舞台刚刚散场，门缝里挤出最后一束光。有人把节目单折成扇子，递给站在旁边的人。")
    stop("First","第一教学楼",0,1754,463,62,20,0,"class",4)
    stop("Second","第二教学楼",0,1723,421,87,21,0,"class",4)
    stop("NorthHall","教技中心 · 网络信息中心",0,1681,335,86,25,0,"class",3)
    stop("NorthOffice","车库",0,1562,264,65,33,0,"red",3)
    stop("Admin","行政大楼",0,1664,265,64,23,0,"arts",3)
    stop("Grove","林间小径",0,1554,351,70,50,0,"park",note="晴天才看得见的一把算盘，日光是算珠，树影是横梁。")
    stop("Law","法学院",0,1532,422,51,20,0,"red",4)
    stop("Reading","研究生院 · 国际交流与合作处",0,1533,472,53,29,0,"class",3)
    stop("Music","浴室 · 理发室",0,1452,436,49,19,0,"arts",2)
    stop("FirstMeal","第一食堂 · 教工餐厅",0,1449,474,67,22,0,"food",2,"第一块托盘划过桌面，半张借书卡滑了出来。背面写着，别把晚饭也排成一节课。")
    stop("SecondMeal","第二食堂",0,1516,598,42,17,180,"food",2)
    stop("Court","网球场",0,1336,386,90,29,0,"court",front=(1336,411))
    stop("Creek","水杉岸",0,1414,363,11,57,0,"pool",front=(1390,368))
    stop("NewGym","新体育馆",0,1336,293,94,62,0,"gym",2,"把屋顶折成一排白色的肋骨。脚步放轻，还有球落地的回声。")
    stop("Plaza","体育馆广场",0,1263,316,32,13,0,"yard")
    stop("NorthLane","20号楼",0,1204,267,78,24,0,"dorm",18)
    stop("Garden","北园",0,1119,268,48,37,0,"park")
    stop("ThreeMeal","第三食堂",2,1058,437,48,34,-22,"food",2,"两双筷子敲着同一张餐桌。窗外那条斜斜的小路，把午后分成了两截。")
    stop("EastYard","19号楼",0,993,431,43,57,-22,"dorm",5)
    # Wuchuan Road, including the two ends of the diagonal avenue.
    stop("Wuchuan","武川路 111 号",1,799,725,46,8,-73,"gate",note="从这道门进来，朝围挡拐个弯。书脊一样的窗格一直排到路的另一头。")
    stop("Library","英贤图书馆",1,670,741,112,53,-160,"library",7,"从育衡楼到英贤，换了一个还书的地方。把借书卡翻过来，上一位读者和你坐过同一张桌子。")
    stop("GradWorks","研究生大楼（在建）",1,528,673,102,118,23,"works",3,"围挡挡住了近路，沿着外边绕行。有人把从前这片草地上的合影夹进了迎新手册。")
    stop("Stadium","风雨操场",1,667,635,83,49,-22,"gym",2,"一阵雨把跑步的人都赶进来。有人把湿伞排成一列，像一张涨跌不一的柱状图。")
    stop("Fourth","第四教学楼",1,643,580,102,20,23,"class",4,"铃响了。楼前那条斜路忽然涌出好多自行车，等它们过去，香樟叶又落了一地。")
    stop("FourthMeal","第四食堂",1,788,477,43,23,23,"food",2,"有人排队买晚饭，有人在窗口找同桌。赶在这一锅卖完前，留出两只碗。")
    stop("Economy","经济学院",1,736,460,47,28,23,"red",4)
    stop("Shuttle","羽毛球馆",1,646,456,57,34,-22,"gym",2)
    stop("Hoops","排球场",1,591,505,32,30,-22,"court",front=(600,533))
    stop("Account","会计学院楼",1,448,478,85,57,0,"class",5,"一页账本的左右两栏都对上了。夹在中间的银杏叶，该记在哪一边呢？")
    stop("Pond","曲水花园",1,521,525,38,21,0,"pool",front=(517,549))
    stop("Venture","创业中心 · 合作发展处 · 创业学院",1,351,597,43,58,22,"red",3)
    stop("Pool","体育馆游泳池",1,282,639,55,31,22,"gym",2)
    stop("Exchange","学术交流中心",1,404,713,69,25,-21,"arts",3,"出门碰上武东路的晚霞。把胸牌翻过来，记下一句今天没来得及问的话。")
    stop("WudongWest","武东路 288 号",1,251,708,38,8,-20,"gate")
    # South sports district.
    stop("Wudong","武东路 100 号",2,832,904,48,9,-20,"gate",note="进门右手的跑道上有人在等发令。左手那条路，一直通往图书馆的灯。")
    stop("Track","田径运动场",2,1060,782,102,187,23,"field",note="在最外圈多走几步，把一整天没想通的那道题留在弯道上。",front=(983,773))
    stop("Courts","球场边",2,1121,706,25,144,23,"court",front=(1148,690))
    stop("NingyuanA","宁远楼 A",2,1186,661,56,22,23,"class",5,"A 楼和 B 楼门前的脚步声总是隔着半拍。绕到背面，能从树缝里看见操场。")
    stop("NingyuanB","宁远楼 B",2,1150,599,52,24,157,"class",5)
    stop("Birch","林下长椅",2,1267,564,43,29,0,"park",note="长椅这一头晒到太阳，另一头还留在树荫里。刚好够两种心情坐下。")
    stop("Office","教务处",2,1238,799,43,16,23,"class",3)
    stop("Stats","统计学院楼",2,1262,834,45,17,23,"red",3)
    stop("Business","商学院楼",2,1095,919,60,22,23,"red",4)
    third_hall("SouthHall","第三教学楼",2)
    stop("Walk","南园大道",2,1005,949,54,20,23,"park",note="路旁纸树一层叠一层，跑过去像快速翻完一本秋天。")
    stop("Alumni","同济楼 · 人文学院",2,930,897,49,26,23,"red",3)
    stop("Faculty","教工之家 · 教师发展中心",2,881,754,73,31,23,"class",4)
    stop("GymLane","跑道西廊",2,957,824,24,51,23,"arts",2)
    stop("Welcome","武川路志愿者站",1,746,653,18,14,0,"yard",note="站牌下摊着一张被折得柔软的迎新地图。两个第一次来的人，凑出了一条走对的路。")
    stop("Baggage","行李提取处",0,1852,624,22,12,0,"yard",note="箱子上一模一样的红丝带，只能靠那张写着家乡的小纸条分辨。")
    stop("Books","星时书店",0,1237,515,15,19,23,"red",1,"没人认领的书签上，写着一个还没想好结尾的故事。")
    stop("EastGate","国定路东门服务站",0,1781,496,16,12,0,"yard")
    stop("GradGate","武川路迎新路口",2,928,609,16,12,0,"yard")
    stop("Finance","金融学院楼",2,877,807,59,22,23,"class",3)
    stop("Basket","篮球场",0,1336,349,90,27,0,"court",front=(1278,349))
    stop("Eighteen","18号楼",2,1166,628,20,15,23,"dorm",5)
    stop("Student","学生中心",2,1209,737,40,16,23,"arts",2)
    # The July sheet marks a second statistics building beside the bend in
    # the track. The new stops follow the original edition in file order.
    stop("DataScience","统计与数据科学学院楼",2,1174,870,78,18,23,"red",3,caption="统计与数据科学学院")
    third_hall("InfoMgmt","信息管理与工程学院楼",0,"信息管理与工程学院")
    third_hall("Computing","计算机与人工智能学院楼",1,"计算机与人工智能学院")
    # Labelled footprints on the July plan. These are exterior studies:
    # the height, roof, window count and door offsets are illustrative.
    stop("Dorm01","第一宿舍",0,1530,566,55,16,0,"dorm",5)
    stop("Dorm02","第二宿舍",0,1530,524,55,16,0,"dorm",5)
    stop("Dorm03S","南三宿舍",0,1466,555,45,16,0,"dorm",5)
    stop("Dorm03N","北三宿舍",0,1430,522,46,16,0,"dorm",5)
    stop("Dorm04S","南四宿舍",0,1373,551,46,16,0,"dorm",5)
    stop("Dorm04N","北四宿舍",0,1333,521,46,16,0,"dorm",5)
    stop("Dorm05","第五宿舍",0,1357,477,43,17,0,"dorm",5)
    stop("Dorm06","第六宿舍",0,1290,477,43,17,0,"dorm",5)
    stop("Dorm07","第七宿舍",0,1215,437,45,17,-6,"dorm",5)
    stop("Dorm08","第八宿舍",0,1162,399,48,17,-6,"dorm",5)
    stop("Dorm09","第九宿舍",0,1098,367,45,17,0,"dorm",5)
    stop("Dorm10","第十宿舍",0,1048,349,44,18,0,"dorm",5)
    stop("Dorm11","十一宿舍",0,1098,316,43,17,0,"dorm",5)
    stop("Dorm11W","十一西宿舍",0,1048,314,42,17,0,"dorm",5)
    stop("Dorm12","12号楼",2,1137,557,57,16,23,"dorm",6)
    stop("Dorm13","13号楼",2,1116,518,46,15,23,"dorm",6)
    stop("Dorm14","14号楼",2,1096,491,42,15,23,"dorm",6)
    stop("Dorm15","15号楼",2,1200,535,49,17,23,"dorm",6)
    stop("Dorm16","16号楼",2,1174,497,43,16,23,"dorm",6)
    stop("Dorm17","17号楼",2,1148,464,39,15,23,"dorm",6)
    stop("Dorm21","21号楼",1,852,525,37,18,23,"dorm",5)
    stop("Dorm22","22号楼",1,808,540,39,17,23,"dorm",5)
    stop("Dorm23","23号楼",1,760,561,41,18,23,"dorm",5)
    stop("Dorm24","24号楼",1,824,578,39,17,23,"dorm",5)
    stop("Dorm25","25号楼",1,784,604,39,18,23,"dorm",5)
    stop("Dorm26","26号楼",1,784,654,35,21,23,"dorm",5)
    stop("Dorm27","27号楼",0,976,287,62,25,78,"dorm",13)

    stop("FinancePublic","凤凰楼 · 财税投资学院",1,418,554,63,23,22,"red",4)
    stop("AccountingAnnex","会计学院辅楼 · 高级会计审计学院",1,570,456,48,19,22,"class",4)
    stop("Marxism","马克思主义学院",1,718,423,46,22,22,"red",3)
    stop("WestCourts","西区球场",1,641,414,70,24,22,"court",front=(601,430))
    stop("SportDept","体育教学部",1,344,685,33,17,23,"class",3)
    stop("Culture","国际文化交流学院",1,210,799,76,21,-69,"class",4)
    stop("Guard","保卫部办公楼",2,890,669,38,17,23,"class",2)
    stop("Post","快递与后勤办公楼",2,1077,584,37,14,23,"class",2)

    stop("Education","教技中心大楼",0,1692,378,83,22,0,"class",4)
    stop("Dining6","第六食堂",0,1591,422,24,17,0,"food",2)
    stop("LectureEast","阶梯教室（东区）",0,1690,465,42,17,0,"class",2)
    stop("Museum","商学博物馆 · 校史馆",0,1576,510,29,17,0,"red",3)
    stop("Archive","档案馆",0,1612,558,40,16,0,"class",3)
    stop("Clinic","医疗健康服务中心",0,1440,641,82,14,180,"class",2)
    stop("Counsel","心理健康教育中心",0,1637,598,30,19,180,"class",2)
    stop("Payment","财务处 · 学生缴费受理处",0,1577,590,39,12,180,"class",2)
    stop("Textbook","教材中心",0,1778,619,38,12,186,"class",2)
    stop("Parcel","快递中心",0,1866,597,29,11,69,"class",1)
    stop("Research","科研实验楼",2,1341,634,60,17,66,"class",6)
    stop("Digital","数字经济学院 · 前沿交叉研究院",2,1281,661,66,40,23,"class",6,caption="数字经济学院")
    stop("Youth","团委 · 招生就业处",2,1230,762,32,12,23,"class",3)
    stop("Media","新闻与社会高等研究院",2,1041,907,31,20,23,"class",3)
    stop("LectureSouth","阶梯教室（南区）",2,1219,894,32,13,23,"class",2)
    stop("Retired","离退休处办公室",2,1274,867,38,12,203,"class",2)
    stop("Fitness","体测中心",2,1197,1043,82,12,200,"class",2)
    stop("Languages","外国语学院 · 数学学院",0,1684,598,47,18,0,"class",5)
    stop("Public","公共管理学院 · 匡时书院",0,1734,598,47,18,0,"class",5)
    # The map only points north towards Sanmen. Mark the direction at the
    # road junction instead of assuming the off-sheet flats are on campus.
    stop("Sanmen","往三门路研究生公寓",0,916,368,10,7,0,"road",caption="往三门路研究生公寓")


    def pool(key, x,y,w,h,n=28):
        return dict(id=key,navigable=False,bank=line([(x+w*cos(i*2*pi/n),y+h*sin(i*2*pi/n)) for i in range(n)]))
    waters=[pool("Mirror",1683,512,20,14),pool("NorthCreek",1410,390,8,68),
            pool("Bend",520,518,31,10),pool("SouthPool",842,842,8,17)]
    return dict(edition=2,name="Sufe",title="主校区",regions=["国定路","武川路","武东路"],
                entry=[*xy(1834,514),270],edge=edge,waters=waters,roads=[],sites=sites)


def connect(page):
    """Lay the promenades between fixed gates, then link every public entrance.
    Route around the expanded building footprint, not the decorative roofline.
    """
    from heapq import heappop, heappush
    from itertools import combinations
    edge=sh.Polygon(pairs(page["edge"]))
    blocks = [box_at(p["x"],p["z"],p["w"],p["d"],p["angle"])
              for p in page["sites"] if p["form"] not in OPEN or p["form"] in ("field","court")]
    # Only solid gate supports and wall panels obstruct the approaches.
    for gate in (s for s in page["sites"] if s["form"]=="gate"):
        a=radians(gate["angle"])
        supports = GUODING_WALLS if gate["id"]=="Guoding" else [
            ((gate["w"]/2-.57)*side,1.06,1.32,4.8) for side in (-1,1)]
        for offset,w,d,_ in supports:
            blocks.append(box_at(gate["x"]+offset*cos(a),gate["z"]-offset*sin(a),w,d,gate["angle"]))
    blocks.extend(sh.Polygon(pairs(w["bank"])) for w in page["waters"])
    assert all(edge.covers(b) for b in blocks)
    assert all(not a.intersects(b) for a,b in combinations(blocks,2))
    # Leave room for the porches, planting and bike racks as both paths
    # turn around the ends of the row on the way to the fitness centre.
    for site in page["sites"]:
        if site["id"]=="Second":
            # Route the west approaches in front of the trees and colonnade.
            blocks.append(box_at(site["x"],site["z"]-site["d"]/2-1.09,site["w"],2.18,0))
        if site["id"] in ("InfoMgmt","SouthHall"):
            a=radians(site["angle"])
            offset=site["d"]/2+1.7
            blocks.append(box_at(site["x"]-sin(a)*offset,site["z"]-cos(a)*offset,
                                 site["w"],3.4,site["angle"]))
    walk = edge.buffer(-1.01,join_style="mitre") - sh.union_all(
        [shape.buffer(1.01,join_style="mitre") for shape in blocks])
    stops={p["id"]:tuple(p["front"]) for p in page["sites"]}
    # Secondary entries share a footpath, not a second map listing.
    for site in page["sites"]:
        if site["id"] in ("InfoMgmt","Computing","SouthHall"):
            a=radians(site["angle"])
            offset=site["d"]/2+2.85
            stops[site["id"]+"Rear"]=(round(site["x"]+sin(a)*offset,3),
                                       round(site["z"]+cos(a)*offset,3))
    # Start on the street side of the nameplate. Keep the welcome booth
    # connected to the plaza inside the gate.
    stops["Start"]=tuple(page["entry"][:2])
    stops["Forecourt"]=tuple(xy(1776,514))
    stops["WestCourt"]=tuple(xy(770,716))
    # The extra pavement nodes partition the three gate forecourts.
    stops["StudentCourt"]=tuple(xy(1230,697))
    stops["ArtsCorner"]=tuple(xy(1844,564))
    stops["SouthCourt"]=tuple(xy(843,879))
    stops["PoolCourt"]=tuple(xy(266,689))
    for key,pt in stops.items():
        if not walk.covers(sh.Point(pt)):
            raise ValueError("Door conflict at "+key)
    route = walk.buffer(-.085,join_style="mitre")
    nodes=list(stops.values())
    for poly in sh.get_parts(route):
        for ring in [poly.exterior,*poly.interiors]:
            for x,z in ring.coords[:-1]:
                nodes.append((round(x,3),round(z,3)))
    # Visibility edges are evaluated lazily. One path can use multiple streets.
    from functools import lru_cache
    import numpy as np
    grid=np.array(nodes)
    sh.prepare(walk)
    @lru_cache(None)
    def adjacent(start):
        rays=sh.linestrings(np.stack([np.broadcast_to(start,grid.shape),grid],axis=1))
        return [nodes[i] for i in np.flatnonzero(sh.covers(walk,rays)) if nodes[i]!=start]
    def dist(a,b): return hypot(a[0]-b[0],a[1]-b[1])
    def link(a,b):
        src,end=stops[a],stops[b]
        queue=[(0.,0.,[src])]
        seen=set()
        while queue:
            _,cost,path=heappop(queue)
            pt=path[-1]
            if pt in seen: continue
            seen.add(pt)
            if pt==end: return path
            for nxt in adjacent(pt):
                if nxt in seen: continue
                score=cost+dist(pt,nxt)+.6
                heappush(queue,(score+dist(nxt,end),score,path+[nxt]))
        raise ValueError("No route "+a+" to "+b)
    walks=[
        "Start Guoding Forecourt RoundPool Yuheng FirstMeal Plaza ThreeMeal EastYard FourthMeal Fourth GradWorks Exchange PoolCourt WudongWest",
        "Wuchuan Faculty SouthCourt Wudong", "SouthCourt Walk Business Courts NingyuanA NingyuanB ThreeMeal",
        "RoundPool First Second NorthHall NorthOffice Admin NorthLane NewGym Plaza",
        "Yuheng Red Arts First","Red SecondMeal FirstMeal Music Law Grove Court Creek Plaza",
        "Law Reading FirstMeal","Grove NorthHall","NorthLane Garden ThreeMeal",
        "ThreeMeal Birch FirstMeal","FourthMeal WestCourt Wuchuan Library GradWorks",
        "FourthMeal Economy Shuttle Hoops Pond Account Venture Pool PoolCourt",
        "Pond GradWorks","Fourth Stadium Library","Hoops Fourth","Shuttle Account",
        "SouthCourt Alumni GymLane Track Faculty","Track ThreeMeal","Walk InfoMgmt","SouthHall LectureSouth","Stats Office Courts",
        "Birch NingyuanB","Exchange Venture","EastGate Forecourt","Arts ArtsCorner Baggage","Welcome FourthMeal","Welcome WestCourt","Books Birch","Books ThreeMeal","GradGate Faculty","GradGate EastYard","Finance SouthCourt","Basket Plaza","Eighteen Student Office","Court NewGym",
        "Dorm01 Dorm02 Reading Law Grove NorthOffice",
        "Dorm01 Payment SecondMeal Clinic Research Digital StudentCourt Student",
        "Dorm03S Dorm03N FirstMeal","Dorm04S Dorm04N Dorm06 Court",
        "Dorm01 Dorm03S Dorm04S Birch Dorm15 Dorm16 Dorm17 Dorm07 Dorm08",
        "Dorm04N Dorm05 Dorm06 Dorm07","Dorm05 FirstMeal","Dorm12 Dorm13 Dorm14 ThreeMeal",
        "Dorm15 Dorm12 NingyuanB","Dorm16 Books","Dorm08 Dorm09 Dorm10 Dorm11W Dorm11 Garden",
        "Dorm10 EastYard","Dorm27 Dorm11W","Dorm09 Plaza",
        "FourthMeal Dorm22 Dorm21 Dorm24 Dorm25 Dorm26 WestCourt","Dorm22 Dorm23 Welcome",
        "Economy Marxism WestCourts AccountingAnnex Account",
        "FinancePublic Pond","FinancePublic Venture","Exchange SportDept WudongWest",
        "WudongWest Culture","Guard Faculty","Post NingyuanB","Post ThreeMeal",
        "NorthHall Education Second Dining6 Law","First LectureEast RoundPool",
        "Yuheng Museum Archive Counsel Red","Museum Reading","Counsel SecondMeal",
        "Red Textbook Parcel Baggage","Counsel Languages Public Textbook",
        "GradGate Sanmen", "Sanmen EastYard","Student Youth Office",
        "Walk Media Business","DataScience LectureSouth Retired Stats","SouthHall SouthHallRear ComputingRear InfoMgmtRear InfoMgmt",
        "ComputingRear Fitness",
        "Stats DataScience Business InfoMgmt Computing SouthHall"]
    # Keep a full-width walk between the west wall of First and the lecture
    # theatre. The return under the glazed link exits east of the portico.
    east_walks = {
        ("First", "Second"): [(216.108,stops["First"][1]), (216.108,51.963)],
        ("First", "LectureEast"): [(216.108,stops["First"][1])],
        ("Second", "EastGate"): [(240.2,stops["Second"][1]), (240.2,40.6)],
    }
    walks.append("Second EastGate")
    linked=set()
    for i,seq in enumerate(walks):
        keys=seq.split()
        for a,b in zip(keys,keys[1:]):
            linked.update([a,b])
            via=east_walks.get((a,b))
            points=[stops[a],*via,stops[b]] if via else link(a,b)
            width=2.44 if via or (a,b) in (("RoundPool","First"),("Arts","First")) else 1.94 if i<2 else 1.5
            page["roads"].append(dict(kind="lane" if i<2 else "path",width=width,
                line=[n for point in points for n in point]))
    assert set(stops)==linked, set(stops)-linked
    # The entrance forecourt meets a short playable stretch of Guoding Road.
    # Keep the camera and the walkers comfortably inside the paper edge.
    page["roads"][0]["width"]=7.8
    page["roads"][1]["width"]=4.6
    page["roads"].append(dict(kind="street", width=6.3,
                              line=line([(1848,458),(1848,514),(1848,538)])))
    page["roads"].append(dict(kind="lane",width=3.0,line=[*stops["Start"],*xy(1848,514)]))
    # The walker can pass the fountain on either side. Mirror the northern
    # approach with a south path from the gate to the museum steps.
    page["roads"].append(dict(kind="path",width=1.86,
        line=[*stops["Forecourt"],*line([(1745,527),(1713,528),(1695,531),
              (1682,532),(1662,530),(1656,525)]),*stops["Yuheng"]]))
    # Wuchuan Road runs between the fences of the two districts.
    page["roads"].append(dict(kind="street",width=4.8,line=line(
        [(918,359),(903,441),(916,503),(838,694),(824,735),(815,766)])))
    # Two surface approaches. The path under the street has its own camera
    # and is deliberately not an at-grade crossing on the outdoor grid.
    page["roads"].append(dict(kind="path",width=1.74,
        line=[*stops["FourthMeal"],*line([(816,485),(819,473),(801,435),
              (810,416),(833,397),(852,389)])]))
    page["roads"].append(dict(kind="path",width=1.64,
        line=[*stops["Dorm11W"],*line([(1004,329),(988,337)])]))
    return page


def write(file,data):
    file.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")


if __name__=="__main__":
    plan=connect(campus())
    write(PLANS/"SufePlan.json",plan)
    Plan("Sufe")
    names=[{k:p[k] for k in ("id","title","note","caption")} for p in plan["sites"]]
    write(SERVICES/"Services/Packs-v3/sufe.json",dict(schema=1, service="sufe",
        scene="Sufe",branch="campus/sufe",edition=plan["edition"],sites=names))
    print(len(names),"stops,",len(plan["roads"]),"paths,",sum(bool(s["note"]) for s in names),"stamps")
