using UnityEngine;
using UnityEngine.InputSystem;
using static ExploreJournal;
using static Paper;

public sealed partial class CampusVisit
{
    static readonly Rect PassageTab=new(611,165,174,39),
        PassageStart=new(25,81,219,42), PassageTurn=new(238,646,152,45),
        PassageLeft=new(402,646,140,45), PassageRight=new(554,646,140,45),
        PassageAuto=new(706,646,202,45), PassageFront=new(920,646,124,45);
    const float GalleryLength=48, StairTop=3.9f;
    Transform eastPortal,westPortal,gallery;
    Material galleryInk;
    bool crossing,automatic;
    float corridorZ,footfall,lookAngle;
    int facing,lookSide;
    Transform ViewPortal=>ViewNow.id switch {
        "WuchuanPassage"=>eastPortal, "WuchuanWest"=>westPortal, _=>null
    };

    void SetUpPassage()
    {
        if (!halls.Find("WuchuanPassage",out eastPortal) ||
            !halls.Find("WuchuanWest",out westPortal) ||
            !halls.Find("WuchuanGallery",out gallery)) return;
        Label(westPortal,"18",-1.492f,2.849f,-.581f,.229f,"fffdf8");
        Label(westPortal,"国定路校区",-.485f,2.958f,-.563f,.192f,"fffef1");
        Label(westPortal,"Guoding Road Campus",-.485f,2.737f,-.563f,.104f,"efeadd");
        Label(westPortal,"地铁",.974f,2.958f,-.563f,.192f,"fffef1");
        Label(westPortal,"Subway",.974f,2.737f,-.563f,.123f,"efeadd");
        gallery.gameObject.SetActive(false);
    }

    void PrintGallery()
    {
        galleryInk=new Material(Resources.Load<Shader>("SufePassage")) {
            mainTexture=Resources.Load<Texture2D>("SufeTerms")
        };
        gallery.GetComponent<MeshRenderer>().sharedMaterial=galleryInk;
        foreach(int z in new[]{3,24,45})
        foreach(int side in new[]{1,-1})
        {
            var sign=Group(gallery,0,2.9f,z,"Direction");
            if (side<0) sign.localRotation=Quaternion.Euler(0,180,0);
            Label(sign,"18",-1.64f,0,-.087f,.228f,"fff9df");
            Label(sign,side>0 ? "武川路校区" : "国定路校区",-.44f,.09f,-.085f,.224f,"fffdf1");
            Label(sign,side>0 ? "Wuchuan Road Campus" : "Guoding Road Campus",-.44f,-.125f,-.085f,.108f,"e2ebef");
            Label(sign,"↑",1.64f,0,-.087f,.253f,"fff9df");
            Label(sign,side>0 ? "第四食堂" : "27 号楼",.893f,.025f,-.085f,.158f,"ffe2a0");
        }
    }

    // Only the arrival landing belongs in the saved campus coordinates.
    // Esc leaves the actor and any previously planned outdoor route alone.
    Vector3 Landing(Transform portal)=>portal.TransformPoint(Vector3.back*4.68f);
    Transform ClosestPortal=>(Here-Landing(eastPortal)).sqrMagnitude <
        (Here-Landing(westPortal)).sqrMagnitude ? eastPortal : westPortal;

    void WalkToPortal(Transform portal)
    {
        Turn(Page.Walking);
        supper.Stop();
        target=null;
        goingToGame=false;
        followRoad=false;
        trail.Cancel();
        if (!trail.Aim(Landing(portal))) Tell(W.blocked);
        else Data.bearing=portal.eulerAngles.y;
    }

    void StartPassage(Transform portal)
    {
        if (!galleryInk) PrintGallery();
        gallery.gameObject.SetActive(true);
        crossing=true;
        automatic=false;
        lookSide=0;
        footfall=lookAngle=0;
        facing=portal==eastPortal ? 1 : -1;
        corridorZ=facing==1 ? -2.65f : GalleryLength+2.65f;
        FramePassage();
    }

    void FinishPassage()
    {
        crossing=false;
        gallery.gameObject.SetActive(false);
    }

    void LeavePassage(Transform portal)
    {
        var foot=Landing(portal);
        if (!trail.Sample(foot,out foot.y))
        {
            Turn(Page.Walking);
            Tell(W.blocked);
            return;
        }
        supper.Stop();
        target=null;
        followRoad=goingToGame=false;
        trail.Land(foot);
        Data.bearing=portal.eulerAngles.y;
        dirty=true;
        Turn(Page.Walking);
        Frame(Vector3.zero,1);
        Tell(portal==westPortal ? "已到武川路校区 · 第四食堂方向" : "已到国定路校区 · 27 号楼旁");
    }

    void FramePassage()
    {
        float stair=Mathf.Max(0,-corridorZ,corridorZ-GalleryLength);
        float pitch=Mathf.Clamp(1.7f-Mathf.Min(corridorZ,GalleryLength-corridorZ),0,1)*
            (corridorZ<GalleryLength/2 ? facing : -facing)*15;
        float height=1.53f+.498f*stair+Mathf.Sin(footfall*4.1f)*.016f;
        eye.orthographic=false;
        eye.fieldOfView=65;
        eye.transform.SetPositionAndRotation(gallery.TransformPoint(0,height,corridorZ),
            gallery.rotation*Quaternion.Euler(pitch*(1-Mathf.Abs(lookAngle)/90),
                (facing==1 ? 0 : 180)+lookAngle,0));
    }

    void PassageInput(Keyboard k)
    {
        bool Press(Key key)=>k!=null && k[key].wasPressedThisFrame;
        bool Held(Key key)=>k!=null && k[key].isPressed;
        if (ui.Hit(ViewClose) || Press(Key.Escape) || Press(Key.Digit7))
        {
            Turn(Page.Walking);
            return;
        }
        if (ui.Hit(PassageTurn) || Press(Key.V))
        {
            facing=-facing;
            lookSide=0;
            automatic=false;
        }
        if (ui.Hit(PassageAuto) || Press(Key.Enter))
        {
            automatic=!automatic;
            lookSide=0;
        }
        if (ui.Hit(PassageFront) || Press(Key.Space)) lookSide=0;
        int side=ui.Hit(PassageLeft) || Press(Key.A) || Press(Key.LeftArrow) ? -1 :
            ui.Hit(PassageRight) || Press(Key.D) || Press(Key.RightArrow) ? 1 : 0;
        if (side!=0)
        {
            automatic=false;
            lookSide=side==lookSide ? 0 : side;
        }
        int step=(Held(Key.W) || Held(Key.UpArrow) ? 1 : 0)-
            (Held(Key.S) || Held(Key.DownArrow) ? 1 : 0);
        if (step!=0) automatic=false;
        if (automatic) step=1;
        float dt=Mathf.Min(Time.unscaledDeltaTime,.08f);
        lookAngle=Mathf.MoveTowards(lookAngle,lookSide*85,dt*213);
        float move=facing*step*dt*(Held(Key.LeftShift) ? 7.3f : 4.25f);
        if (Mathf.FloorToInt(footfall/1.53f)!=Mathf.FloorToInt((footfall+Mathf.Abs(move))/1.53f))
            sound.Step(true);
        footfall+=Mathf.Abs(move);
        corridorZ+=move;
        if (corridorZ<=-StairTop) LeavePassage(eastPortal);
        else if (corridorZ>=GalleryLength+StairTop) LeavePassage(westPortal);
        else FramePassage();
    }

    void DrawPassage()
    {
        if (TouchDeck.Keys?.hKey.isPressed==true) return;
        var title=new Rect(25,25,161,42);
        ui.Tab(title,Seal);
        ui.Text("武川人行通道",title,19,PaperWhite);
        var arrow=new Rect(186,25,191,42);
        ui.Tab(arrow,PaperWhite);
        ui.Text(facing==1 ? "国定路 → 武川路" : "武川路 → 国定路",arrow,17,Navy);
        ui.Button("返回   Esc",ViewClose,false,16);
        ui.Button("调头   V",PassageTurn,false,16);
        ui.Button("看左侧   A",PassageLeft,lookSide==-1,16);
        ui.Button("看右侧   D",PassageRight,lookSide==1,16);
        ui.Button(automatic ? "停下   Enter" : "自动走   Enter",PassageAuto,true,17);
        ui.Button("回正  空格",PassageFront,false,15);
        var hint=new Rect(432,594,416,37);
        ui.Tab(hint,Navy);
        ui.Text("W / S  前后走     Shift  快走     H  隐藏界面",hint,16,PaperWhite);
        float progress=Mathf.InverseLerp(-StairTop,GalleryLength+StairTop,corridorZ);
        ui.Tab(new Rect(25,67,352,5),PaperWhite);
        ui.Tab(new Rect(25,67,352*(facing==1 ? progress : 1-progress),5),Seal);
    }
}
