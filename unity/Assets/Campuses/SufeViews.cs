using System;
using UnityEngine;
using UnityEngine.InputSystem;
using static ExploreJournal;

public sealed partial class CampusVisit
{
    // Local to the front of the building. Positive setback points out of the door.
    readonly struct SufeView
    {
        internal readonly string id, title;
        internal readonly Vector3 seat, focus;
        internal readonly float fov;
        internal readonly bool bothSides, link;
        internal SufeView(string id, string title, float x, float y, float setback,
            float aimX, float aimY, float depth, float fov, bool bothSides=false, bool link=false)
        {
            this.id=id;
            this.title=title;
            seat=new Vector3(x,y,-setback);
            focus=new Vector3(aimX,aimY,depth);
            this.fov=fov;
            this.bothSides=bothSides || link;
            this.link=link;
        }
    }

    static readonly SufeView[] sufeViews={
        new("Guoding","国定路 777 号", 2.66f,1.438f,11.95f, 1.53f,1.961f,0, 56),
        new("Guoding","国定路 · 题名墙", 4.66f,1.32f,6.68f, 6.67f,2.212f,0, 51),
        new("Arts","学生艺术中心", 11.82f,1.681f,12.34f, 1.041f,3.498f,0, 43),
        new("Library","英贤图书馆", -4.22f,12.81f,18.8f, -.82f,6.66f,0, 56),
        new("Library","英贤馆 · 借书入口", -5.48f,1.38f,7.1f, -.16f,2.745f,0, 52),
        new("Library","英贤馆 · 玻璃楼梯间", -23.92f,2.58f,1.64f, -13.3f,5.677f,4.61f, 74),
        new("Shuttle","羽毛球馆", -2.7f,2.68f,10.98f, -.71f,2.73f,0, 49),
        new("Shuttle","球场 · 屋架下", -5.91f,1.73f,-3.08f, 1.72f,2.37f,4.42f, 68),
        new("Stadium","风雨操场", 3.92f,5.11f,10.67f, 1.84f,3.21f,0, 62),
        new("Yuheng","育衡楼", -2.41f,2.98f,13.4f, 0,2.85f,0, 46),
        new("Red","红瓦楼", 2.6f,6.84f,13.02f, .61f,5.89f,0, 59),
        new("Guoding","国定路 · 沿街围墙", 28.63f,3.33f,4.53f, 11.4f,1.98f,.62f, 43),
        new("Wuchuan","武川路 · 两侧校界", 24.1f,17.1f,8.9f, -2,2,1, 55),
        new("Dorm23","武川路 · 23 号楼", 3.1f,3.82f,8.43f, -.4f,4.18f,0, 64),
        new("Dorm27","政立路 · 27 号楼", 17.76f,14.59f,28.41f, 3.17f,11.23f,2.48f, 52),
        new("Stats","统计学院楼", 4.23f,3.57f,6.37f, 1.37f,3.31f,0, 63),
        new("DataScience","统计与数据科学学院", -4.92f,2.22f,11.76f, .41f,3.804f,0, 47),
        new("InfoMgmt","信息管理与工程学院", -.58f,1.793f,7.22f, -.16f,2.865f,0, 48, bothSides:true),
        new("Computing","计算机与人工智能学院", -5.51f,1.72f,10.16f, -1.423f,2.241f,0, 41, bothSides:true),
        new("Dorm23","武川路 · 生活区", -13.4f,36.2f,33.5f, 9.7f,0,-3.8f, 57),
        new("Dorm04N","国定路 · 生活区", 24.6f,59.4f,44.6f, 2,0,11.6f, 55),
        new("InfoMgmt","武东路 · 南区院楼", 28.4f,58.8f,22.96f, -14.6f,2,-12.5f, 53),
        new("SouthHall","第三教学楼", 3.9f,2.51f,9.81f, -.34f,3.61f,0, 49, bothSides:true),
        new("Computing","信管 · 计算机 · 三教", 5.28f,20.44f,28.37f, .02f,4.73f,1.381f, 49, bothSides:true),
        new("Computing","三教 · 计算机学院入口", 3.13f,1.441f,6.68f, -.31f,2.08f,0, 44, bothSides:true),
        new("Dorm27","27 号楼 · 红砖窗格", 12.47f,5.37f,10.24f, 4.67f,8.13f,0, 51),
        new("Dorm27","27 号楼 · 一层门廊", 2.28f,1.686f,5.117f, -.314f,2.174f,0, 55),
        new("WuchuanPassage","武川通道 · 国定侧", -3.65f,1.73f,9.59f, -.09f,2.334f,-1.45f, 49),
        new("NorthLane","20 号楼 · 草坪", -14,10.8f,33, 0,10.33f,1.2f,47),
        new("WuchuanWest","武川通道 · 武川侧", 4.07f,1.93f,10.25f, -.11f,1.86f,-1.11f,48),
        new("Dorm12","静思园 · 园门", 9.26f,1.63f,10.3f, 11.4f,2.8f,.2f,50),
        new("Dorm12","静思园 · 六栋宿舍", 29,40,32, 8,4.8f,13,47),
        new("Dorm15","15 号楼 · 阳台", 4,5.35f,10.6f, .3f,4.37f,0,52),
        new("Dorm12","院里的招财猫", 1.922f,1.058f,-8.53f, 2.514f,.837f,10.23f,43),
        new("FirstMeal","第一食堂 · 绿叶餐厅", -2.23f,1.5f,8.95f, .05f,2.53f,0,55),
        new("FirstMeal","绿叶步行街 · 树荫", 17,1.64f,2.34f, -10,1.75f,-2.98f,59),
        new("Dorm05","绿叶街 · 读书角", -14.87f,1.39f,1.87f, -13.19f,1.55f,-7.74f,49),
        new("FirstMeal","绿叶步行街 · 路牌", 14.66f,1.43f,3.18f, 13.38f,1.56f,-7.15f,45),
        new("First","第一教学楼 · 南立面", -4.05f,3.13f,18.87f, .1f,6.31f,0, 49),
        new("First","一教 · 红瓦门廊", 4.03f,1.58f,8.91f, -.5f,2.33f,0, 54),
        new("Second","一教与二教 · 连廊", 2.9f,1.66f,3.71f, 11.3f,3.66f,-3.49f, 54),
        new("Second","二层连廊 · 廊内", 11.395f,4.82f,5.70f, 11.395f,4.82f,-1.27f, 73, link:true),
        new("Second","二教 · 课间", -11.34f,1.58f,3.65f, .25f,3.03f,-.77f, 57),
        new("Second","第二教学楼 · 南立面", -15,17.75f,16, -1,6.7f,1, 54),
        new("First","一教与二教 · 俯瞰", 26.88f,24.19f,-3.49f, -2.36f,6.76f,8.038f, 52)
    };
    static readonly Rect ViewTab=new(243,165,174,39), ViewClose=new(1101,25,151,40),
        ViewPrev=new(308,650,126,44), ViewNext=new(446,650,126,44),
        ViewZoom=new(584,650,141,44), ViewWalk=new(737,650,235,44);
    static readonly Rect LaneTab=new(794,165,202,39);
    static readonly Rect TeachingTab=new(1005,165,192,39);
    static readonly int TeachingView=Array.FindIndex(sufeViews,v=>v.id=="First");
    static readonly Rect ViewSwitch=new(355,25,174,42);
    static readonly int JingsiView=Array.FindIndex(sufeViews,v=>v.id=="Dorm12");
    static readonly int GreenLeafView=Array.FindIndex(sufeViews,v=>v.id=="FirstMeal");
    static bool LaneKey(Keyboard k)=>k!=null && !k.leftAltKey.isPressed &&
        !k.rightAltKey.isPressed && k.digit6Key.wasPressedThisFrame;

    static bool TeachingKey(Keyboard k)=>k!=null && !k.leftAltKey.isPressed &&
        !k.rightAltKey.isPressed && k.digit5Key.wasPressedThisFrame;

    int sufeViewIndex;
    float sufeZoom, linkPosition;
    bool rearView;
    SufeView ViewNow=>sufeViews[sufeViewIndex];
    CampusSheet.Site ViewSite=>Array.Find(sheet.sites,s=>s.id==ViewNow.id);

    bool OpenSufeViews(Keyboard k,Mouse m)
    {
        bool night=m!=null && ui.Hit(LightTab) || k!=null && !k.leftAltKey.isPressed &&
            !k.rightAltKey.isPressed && k.digit0Key.wasPressedThisFrame;
        bool underground=gallery && (m!=null && ui.Hit(PassageTab) || k!=null &&
            !k.leftAltKey.isPressed && !k.rightAltKey.isPressed && k.digit7Key.wasPressedThisFrame);
        bool teaching=m!=null && ui.Hit(TeachingTab) || TeachingKey(k);
        bool lanes=m!=null && ui.Hit(LaneTab) || LaneKey(k);
        if (!CanSeeDay || !(teaching || lanes || underground || night || m!=null && ui.Hit(ViewTab) || k!=null &&
            !k.leftAltKey.isPressed && !k.rightAltKey.isPressed && k.digit8Key.wasPressedThisFrame))
            return false;
        if (jump>0 || voyage.Busy) { Tell(pass.wait); return true; }
        Turn(Page.SufeViews);
        walker.Visible(false);
        // Pulp cuts windows around the walker and lamp in screen coordinates.
        // Leaving those active would punch a hole in the net or a distant wall.
        Shader.SetGlobalVector("_Reader",Vector4.zero);
        Shader.SetGlobalVector("_Friend",Vector4.zero);
        rearView=false;
        sufeZoom=linkPosition=0;
        if (lanes) sufeViewIndex=JingsiView;
        if (teaching) sufeViewIndex=TeachingView;
        if (underground) StartPassage(ClosestPortal);
        else if (night) BeginLights();
        else FrameSufeView();
        return true;
    }

    void FrameSufeView()
    {
        var view=ViewNow;
        var portal=ViewPortal;
        var site=portal ? null : ViewSite;
        Quaternion rotation=portal ? portal.rotation : site.rotation;
        // Rotate around the building centre, keeping the map target at the nameplate.
        if (rearView && view.bothSides && !view.link) rotation*=Quaternion.Euler(0,180,0);
        Vector3 front=portal ? portal.position : site.Centre+rotation*(Vector3.back*(site.d*.5f));
        eye.orthographic=false;
        eye.fieldOfView=view.fov*(1-.48f*sufeZoom);
        if (view.link)
        {
            // The endpoints are eye positions on the bridge, independent of the walker below.
            Vector3 seat=Vector3.Lerp(view.seat,view.focus,linkPosition);
            Vector3 facing=rearView ? Vector3.back : Vector3.forward;
            eye.transform.SetPositionAndRotation(front+rotation*seat,
                rotation*Quaternion.LookRotation(facing-Vector3.up*.054f));
            return;
        }
        eye.transform.SetPositionAndRotation(front+rotation*view.seat,
            rotation*Quaternion.LookRotation(view.focus-view.seat));
    }

    void SufeViewInput(Keyboard k,Mouse m)
    {
        if (lighting) { LightInput(k,m); return; }
        if (crossing) { PassageInput(k); return; }
        if (ViewPortal && (ui.Hit(PassageStart) || k!=null && k.digit7Key.wasPressedThisFrame))
        {
            StartPassage(ViewPortal);
            return;
        }
        if (ViewNow.id=="NorthLane" && (ui.Hit(LightTab) || k!=null && k.digit0Key.wasPressedThisFrame))
        {
            BeginLights();
            return;
        }
        if (ui.Hit(ViewClose) || k!=null && (k.escapeKey.wasPressedThisFrame || k.digit8Key.wasPressedThisFrame))
        {
            Turn(Page.Walking);
            return;
        }
        if (ui.Hit(ViewWalk) || k!=null && k.enterKey.wasPressedThisFrame)
        {
            if (ViewPortal) WalkToPortal(ViewPortal);
            else WalkToSufe(ViewNow.link && rearView ? Array.Find(sheet.sites,s=>s.id=="First") : ViewSite);
            return;
        }
        if (ViewNow.bothSides && (ui.Hit(ViewSwitch) || k!=null && k.vKey.wasPressedThisFrame))
        {
            rearView=!rearView;
            FrameSufeView();
            return;
        }
        if (TeachingKey(k) || LaneKey(k) || sufeViewIndex>=JingsiView && ui.Hit(ViewSwitch))
        {
            sufeViewIndex=TeachingKey(k) ? TeachingView :
                sufeViewIndex>=JingsiView && sufeViewIndex<GreenLeafView ? GreenLeafView : JingsiView;
            rearView=false;
            sufeZoom=linkPosition=0;
            FrameSufeView();
            return;
        }
        int step=ui.Hit(ViewPrev) || k!=null && k.leftArrowKey.wasPressedThisFrame ? -1 :
            ui.Hit(ViewNext) || k!=null && k.rightArrowKey.wasPressedThisFrame ? 1 : 0;
        if (step!=0)
        {
            sufeViewIndex=(sufeViewIndex+step+sufeViews.Length)%sufeViews.Length;
            rearView=false;
            sufeZoom=linkPosition=0;
        }
        if (ViewNow.link && k!=null)
        {
            int move=(k.wKey.isPressed ? 1 : 0)-(k.sKey.isPressed ? 1 : 0);
            linkPosition=Mathf.Clamp01(linkPosition+move*(rearView ? -1 : 1)*Time.unscaledDeltaTime*.32f);
        }
        float delta=m==null ? 0 : m.scroll.ReadValue().y;
        if (k!=null && k.upArrowKey.wasPressedThisFrame) delta=1;
        if (k!=null && k.downArrowKey.wasPressedThisFrame) delta=-1;
        if (delta!=0) sufeZoom=Mathf.Clamp01(sufeZoom+Mathf.Sign(delta)*.2f);
        if (ui.Hit(ViewZoom)) sufeZoom=sufeZoom>0 ? 0 : 1;
        FrameSufeView();
    }

    void DrawSufeView()
    {
        if (crossing) { DrawPassage(); return; }
        if (lighting) { DrawLights(); return; }
        if (TouchDeck.Keys?.hKey.isPressed==true) return;
        ui.Tab(new Rect(25,25,99,42),Seal);
        ui.Text($"{sufeViewIndex+1:00} / {sufeViews.Length:00}",new Rect(25,25,99,42),17,PaperWhite);
        ui.Tab(new Rect(124,25,219,42),PaperWhite);
        ui.Text(ViewNow.title,new Rect(124,25,219,42),19,Navy);
        if (ViewNow.id=="NorthLane") ui.Button("0   毕业亮灯",LightTab,true,16);
        if (ViewNow.link)
            ui.Button("V 转身  ·  W/S 移动",ViewSwitch,false,16);
        else if (ViewNow.bothSides)
            ui.Button(rearView ? "V   看挂牌正门" : "V   看另一侧",ViewSwitch,false,16);
        else if (sufeViewIndex>=JingsiView)
            ui.Button(sufeViewIndex<GreenLeafView ? "6   去看绿叶街" : "6   去看静思园",ViewSwitch,false,16);
        if (ViewPortal) ui.Button("7   进入地下通道",PassageStart,true,16);
        ui.Button("退出   Esc",ViewClose,false,16);
        ui.Button("←   上一景",ViewPrev,false,16);
        ui.Button("下一景   →",ViewNext,false,16);
        ui.Button(sufeZoom>0 ? "还原" : "拉近",ViewZoom,false,16);
        string walk=ViewNow.link ? (rearView ? "走到一教楼下" : "走到二教楼下") :
            rearView ? "走到挂牌正门" : "步行到这里";
        ui.Button(walk+"   Enter",ViewWalk,true,17);
    }
}
