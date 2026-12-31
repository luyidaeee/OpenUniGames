"""Print the ink map and collectible seals directly from the walking plan."""
from math import ceil, cos, sin, pi
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from campus_plan import Plan
from sufe_perimeter import runs
import os

plan=Plan("Sufe")
out=Path(__file__).resolve().parent.parent/"Assets/Campuses/Prints"
ink="#1e5959"
red="#ac3935"
paper="#fff5d9"


def map_sheet():
    x0,y0,x1,y1=plan.edge.bounds
    width=2048
    k=(width-1)/(x1-x0)
    canvas=Image.new("RGB",(width,1+round(k*(y1-y0))),"#f9ebcf")
    d=ImageDraw.Draw(canvas)
    def pts(coords):
        return [((x-x0)*k,(y1-z)*k) for x,z in coords]
    d.polygon(pts(plan.edge.exterior.coords),"#c7d198",ink,5)
    for pool in plan.pools.values():
        d.polygon(pts(pool.exterior.coords),"#64b3c0",ink,3)
    for path,w in zip(plan.sidewalks,plan.widths):
        d.line(pts(path.coords),paper,round(k*w),joint="curve")
    for a,b,_ in runs(plan):
        d.line(pts([a,b]),"#913d32",3)
    for s in plan.sites.values():
        if s.floors or s.form in ("field","court","gate"):
            p=pts(s.outline.exterior.coords)
            d.polygon([(x+4,y+6) for x,y in p],"#869873")
            d.polygon(p,"#cf8058" if s.form=="dorm" else "#75afa5" if s.form in ("field","court","gym") else "#edab71" if s.floors else red,"#994739",3)
            d.line(p[:2],paper,4)
    canvas.save(out/"SufeInk.png")


def seals():
    cells=[s for s in plan.sites.values() if s.note]
    sheet=Image.new("RGBA",(5*256,ceil(len(cells)/5)*256))
    font=os.environ.get("SUFE_FONT","/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc")
    for i,s in enumerate(cells):
        c=Image.new("RGBA",(512,512))
        d=ImageDraw.Draw(c)
        dye=[red,ink,"#a86620"][s.zone]
        d.ellipse((22,22,490,490),outline=dye,width=12)
        d.ellipse((44,44,468,468),outline=dye,width=4)
        def path(*pairs,w=10):d.line(pairs,dye,w,joint="curve")
        def ring(x,y,r):d.ellipse((x-r,y-r,x+r,y+r),outline=dye,width=9)
        if s.form in ("yard","park"):
            path((146,265),(146,186),(256,106),(366,186),(366,265))
            path((114,197),(398,197))
            d.rectangle((201,217,311,266),outline=dye,width=9)
        elif s.form=="pool":
            path((135,198),(368,198),(315,254),(193,254),(135,198))
            path((200,181),(246,98),(246,181),(200,181))
            path((273,121),(340,179),(273,179),(273,121))
        elif s.form in ("gym","field"):
            ring(256,186,86)
            path((170,186),(342,186))
            for a in (0,180): d.arc((217,100,295,272),a,a+180,dye,8)
        elif s.form=="food":
            d.arc((135,110,377,265),0,180,dye,11)
            path((129,184),(383,184))
            for x in [206,256,306]: path((x,153),(x-9,129),(x+10,106))
        else:
            path((133,260),(379,260))
            span=7 if s.form=="library" else 4
            for j in range(span+1):
                x=154+204*j/span
                path((x,185),(x,260),w=12)
            path((117,170),(256,103 if s.form!="gate" else 143),(395,170),(117,170))
        text=s.title.split(" ")[0].split("（")[0]
        f=ImageFont.truetype(font,min(52,287//len(text)),index=2)
        d.text((256,332),text,font=f,anchor="mm",fill=dye)
        d.text((256,405),f"SUFE  ·  {i+1:02}",font=ImageFont.truetype(font,29),anchor="mm",fill=dye)
        sheet.paste(c.resize((256,256),Image.Resampling.LANCZOS),(i%5*256,i//5*256))
    sheet.save(out/"SufeSeals.png")


if __name__=="__main__":
    map_sheet()
    seals()
