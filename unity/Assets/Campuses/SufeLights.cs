using System;
using System.Collections;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.InputSystem;
using static ExploreJournal;

// A temporary graduation night in the normal campus scene. The light matrix
// belongs to this visit. Only an explicit photograph writes to the album.
public sealed partial class CampusVisit
{
    static readonly Rect LightTab=new(426,165,176,39);
    static readonly Rect LightLeave=new(1104,24,150,42);
    static readonly Rect LightAngle=new(24,81,156,39);
    static readonly Rect LightSave=new(758,648,186,46), LightWalk=new(955,648,204,46);
    static Rect LightTool(int i)=>new(119+i*128,648,117,46);
    static readonly string[] LightNames={"SUFE","2026","爱心","熄灯","撤销  Z"};
    const int Columns=20, Rows=15;
    sealed class WindowArt : IDisposable
    {
        public readonly Transform wall;
        readonly Material lamp;
        readonly Texture2D texture;
        readonly Bounds field;
        readonly Color32[] pixels=new Color32[Rows*Columns];
        readonly List<bool[]> history=new();
        bool[] bits=new bool[Rows*Columns];
        int last=-1;
        bool drawing,bright;
        internal int Count { get; private set; }
        internal bool CanUndo => history.Count>0;
        internal WindowArt(Transform surface)
        {
            // One extra draw call, sharing the authored sheet. A small point
            // texture drives all 300 windows in both gameplay and the postcard.
            var mesh=surface.GetComponent<MeshFilter>().sharedMesh;
            field=mesh.bounds;
            var panel=new GameObject("TwentyGraduationLights");
            wall=panel.transform;
            wall.SetParent(surface,false);
            wall.localPosition=Vector3.back*.093f;
            panel.AddComponent<MeshFilter>().sharedMesh=mesh;
            texture=new Texture2D(Columns,Rows,TextureFormat.RGBA32,false,true) {
                filterMode=FilterMode.Point, wrapMode=TextureWrapMode.Clamp
            };
            lamp=new Material(Resources.Load<Shader>("SufeWindowLights")) { mainTexture=texture };
            lamp.SetVector("_Extent",new Vector4(field.min.x,field.min.y,field.size.x,field.size.y));
            var renderer=panel.AddComponent<MeshRenderer>();
            renderer.sharedMaterial=lamp;
            renderer.shadowCastingMode=UnityEngine.Rendering.ShadowCastingMode.Off;
            renderer.receiveShadows=false;
            Preset(0);
            history.Clear();
        }

        internal int Pick(Camera camera,Vector2 screen)
        {
            Ray ray=camera.ScreenPointToRay(screen);
            Plane plane=new(wall.forward,wall.position);
            if (!plane.Raycast(ray,out float distance)) return -1;
            Vector3 q=wall.InverseTransformPoint(ray.GetPoint(distance))-field.min;
            int x=Mathf.FloorToInt(q.x/field.size.x*Columns);
            int y=Rows-1-Mathf.FloorToInt(q.y/field.size.y*Rows);
            return x>=0 && x<Columns && y>=0 && y<Rows ? y*Columns+x : -1;
        }
        internal void Hover(int index)=>lamp.SetFloat("_Cursor",index);
        void Remember()
        {
            if(history.Count>=32) history.RemoveAt(0);
            history.Add((bool[])bits.Clone());
        }
        void Paint()
        {
            Count=0;
            for (int i=0;i<bits.Length;i++)
            {
                if (bits[i]) Count++;
                int bottom=(Rows-1-i/Columns)*Columns+i%Columns;
                pixels[bottom]=bits[i]?new Color32(255,255,255,255):new Color32(0,0,0,255);
            }
            texture.SetPixels32(pixels);
            texture.Apply(false,false);
        }
        static readonly string[] Letters={
            "11111000111100011111","10011001100110011111",
            "11111000111010001000","11111000111010001111"
        };
        static readonly string[] Year={
            "11110001111110001111","11111001100110011111",
            "11110001111110001111","11111000111110011111"
        };
        void Mark(int x,int y,int width,int scale,string cells)
        {
            for (int i=0;i<cells.Length;i++)
                if (cells[i]=='1')
                    for (int v=0;v<scale;v++)
                        for (int u=0;u<scale;u++)
                            bits[(y+i/width*scale+v)*Columns+x+i%width*scale+u]=true;
        }
        internal void Preset(int which)
        {
            EndStroke();
            if (which==4)
            {
                if (!CanUndo) return;
                bits=history[history.Count-1];
                history.RemoveAt(history.Count-1);
            }
            else
            {
                Remember();
                Array.Clear(bits,0,bits.Length);
                const string heart="01100110"+"11111111"+"11111111"+"01111110"+"00111100"+"00011000";
                if (which is 0 or 1)
                {
                    var glyph=which==0 ? Letters : Year;
                    for(int j=0;j<4;j++) Mark(j*5,1,4,1,glyph[j]);
                    Mark(6,8,8,1,heart);
                }
                else if (which==2) Mark(2,1,8,2,heart);
            }
            Paint();
        }
        internal void EndStroke() { drawing=false; last=-1; Hover(-1); }
        internal void Stroke(int index,bool start)
        {
            if (start)
            {
                EndStroke();
                if (index<0) return;
                Remember();
                drawing=true;
                bright=!bits[index];
            }
            if (!drawing || index==last) return;
            if (index<0) { last=-1; return; }
            // Interpolate quick swipes, including diagonal ones, in window space.
            if (last<0) last=index;
            int col=last%Columns,row=last/Columns;
            int dx=index%Columns-col,dy=index/Columns-row;
            int steps=Mathf.Max(1,Mathf.Abs(dx),Mathf.Abs(dy));
            for (int j=1;j<=steps;j++)
            {
                int x=col+Mathf.RoundToInt(dx*(float)j/steps);
                int y=row+Mathf.RoundToInt(dy*(float)j/steps);
                bits[y*Columns+x]=bright;
            }
            last=index;
            Paint();
        }
        public void Dispose()
        {
            if (wall) UnityEngine.Object.Destroy(wall.gameObject);
            UnityEngine.Object.Destroy(lamp);
            UnityEngine.Object.Destroy(texture);
        }
    }

    WindowArt lightArt;
    CampusSheet.Site lightSite;
    bool lighting,fromLawn,lightCapture;
    string lightNote;
    float lightUntil;

    void BeginLights()
    {
        if (lightArt==null)
        {
            if(!halls.Find("TwentyWindowField",out var surface)) { FrameSufeView(); return; }
            lightSite=Array.Find(sheet.sites,s=>s.id=="NorthLane");
            lightArt=new WindowArt(surface);
        }
        lighting=true;
        fromLawn=false;
        lightUntil=0;
        var ink=SkyTheme.Night.Ink();
        sun.color=ink.lamp;
        sun.intensity=.47f;
        sun.shadowStrength=.6f;
        ExploreSky.Apply(SkyTheme.Night,RenderSettings.skybox,sun,sheet.entry[2],0,ink.high,ink.horizon,1);
        FrameLights();
    }
    void EndLights()
    {
        lighting=false;
        lightArt.EndStroke();
        rig.Day();
    }
    void FrameLights()
    {
        var site=lightSite;
        Vector3 front=site.Centre+site.rotation*(Vector3.back*(site.d*.5f));
        var seat=fromLawn?new Vector3(8,2.1f,-26):new Vector3(0,10.85f,-31);
        var focus=new Vector3(0,fromLawn?10f:10.85f,0);
        eye.orthographic=false;
        eye.fieldOfView=fromLawn?51:47;
        eye.transform.SetPositionAndRotation(front+site.rotation*seat,
            site.rotation*Quaternion.LookRotation(focus-seat));
    }

    IEnumerator LightPhoto()
    {
        lightCapture=true;
        lightArt.EndStroke();
        yield return new WaitForEndOfFrame();
        Texture2D shot=null;
        bool saved=false;
        try
        {
            shot=ScreenCapture.CaptureScreenshotAsTexture();
            saved=shot && photoMode.SaveCapturedTexture(shot,out _);
        }
        catch (Exception ex) { Debug.LogWarning(ex.Message); }
        finally
        {
            if (shot) Destroy(shot);
            lightCapture=false;
        }
        lightNote=saved ? "已保存到本地相册" : "保存失败，请检查相册目录";
        lightUntil=Time.unscaledTime+2.5f;
    }

    static readonly Key[] LightKeys={Key.Digit1,Key.Digit2,Key.Digit3,Key.Digit4,Key.Z};
    void LightInput(Keyboard k,Mouse m)
    {
        if (lightCapture) return;
        bool Pressed(Key key)=>k!=null && k[key].wasPressedThisFrame;
        if (ui.Hit(LightLeave) || Pressed(Key.Escape) || Pressed(Key.Digit0))
        {
            Turn(Page.Walking);
            return;
        }
        if (ui.Hit(LightWalk) || Pressed(Key.Enter))
        {
            WalkToSufe(lightSite);
            return;
        }
        if (ui.Hit(LightSave) || Pressed(Key.P))
        {
            StartCoroutine(LightPhoto());
            return;
        }
        if (ui.Hit(LightAngle) || Pressed(Key.V))
        {
            lightArt.EndStroke();
            fromLawn=!fromLawn;
            FrameLights();
            return;
        }
        for (int i=0;i<LightNames.Length;i++)
        {
            if (!ui.Hit(LightTool(i)) && !Pressed(LightKeys[i])) continue;
            lightArt.Preset(i);
            return;
        }
        if (m==null) { lightArt.EndStroke(); return; }
        int cell=lightArt.Pick(eye,m.position.ReadValue());
        var button=m.leftButton;
        if (button.isPressed || button.wasPressedThisFrame)
            lightArt.Stroke(cell,button.wasPressedThisFrame);
        if (button.wasReleasedThisFrame) lightArt.EndStroke();
        lightArt.Hover(k!=null && k.hKey.isPressed ? -1 : cell);
    }
    void DrawLights()
    {
        if (lightCapture || TouchDeck.Keys?.hKey.isPressed==true) return;
        ui.Tab(new Rect(24,24,118,42),Seal);
        ui.Text("20 号楼",new Rect(24,24,118,42),19,PaperWhite);
        ui.Tab(new Rect(142,24,189,42),PaperWhite);
        ui.Text($"毕业夜   {lightArt.Count} / 300",new Rect(142,24,189,42),18,Navy);
        ui.Button("退出   Esc",LightLeave,false,16);
        ui.Button(fromLawn?"正面看   V":"去草坪   V",LightAngle,false,16);
        var hint=new Rect(408,595,464,37);
        ui.Tab(hint,Navy);
        ui.Text(Time.unscaledTime<lightUntil ? lightNote : "点击或拖动窗格画图案     按住 H 隐藏操作栏",hint,16,PaperWhite);
        for(int i=0;i<LightNames.Length;i++)
            ui.Button(i<4 ? $"{i+1}   {LightNames[i]}" : LightNames[i],LightTool(i),false,16);
        ui.Button("拍照留念   P",LightSave,true,17);
        ui.Button("走到楼下   Enter",LightWalk,false,16);
    }
}
