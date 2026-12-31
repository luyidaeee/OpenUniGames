using System;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.InputSystem;
using static ExploreJournal;

// Visiting this campus starts one optional day. Leaving ends the round, without
// modifying the shared archive, supper, or anyone else's achievements.
public sealed partial class CampusVisit
{
    [Serializable] sealed class DaySheet
    {
        [Serializable] internal sealed class Errand
        {
            public string id, task, requires, after;
            public int cost;
            [NonSerialized] internal CampusSheet.Site place;
        }
        [Serializable] internal sealed class Ending { public string[] when; public string title, text; }
        public int slots, cash;
        public Errand[] events;
        public Ending[] endings;

        [NonSerialized] internal HashSet<string> done;
        internal int spent, cursor;
        internal string news;
        internal bool Over => done.Count >= slots;
        internal bool Locked(Errand e) => !string.IsNullOrEmpty(e.requires) && !done.Contains(e.requires);
        internal string Blocked(Errand e)
        {
            if (done.Contains(e.id)) return "已记账";
            if (Locked(e)) return "先去"+Array.Find(events,p=>p.id==e.requires).place.title;
            return spent+e.cost>cash ? "零钱不够" : null;
        }
        internal void Reset()
        {
            cursor=spent=0;
            news=null;
            done.Clear();
        }
    }

    DaySheet sufe;
    static readonly Rect DayBookTab=new(25,165,209,39), DayClose=new(274,542,200,46),
                         DayAction=new(612,542,396,46);
    static Rect DayRow(int i)=>new(274,191+i*47,736,42);

    void BindSufeDay()
    {
        if (sheet.name!="Sufe") return;
        sufe=JsonUtility.FromJson<DaySheet>(Resources.Load<TextAsset>("SufeDay").text);
        sufe.done=new HashSet<string>();
        foreach (var e in sufe.events)
            e.place=Array.Find(sheet.sites,s=>s.id==e.id) ?? throw new FormatException("Missing SUFE site "+e.id);
    }

    bool CanSeeDay => sufe!=null && !voyage.Riding && !ui.Scenic && emoteWheelGui?.IsOpen!=true;
    bool AtDayStop(DaySheet.Errand e) => (Here-e.place.Door).sqrMagnitude<=spec.reach*spec.reach;
    bool OpenDay(Keyboard k,Mouse m)
    {
        if (!CanSeeDay || !(m!=null && ui.Hit(DayBookTab) || k!=null &&
            !k.leftAltKey.isPressed && !k.rightAltKey.isPressed && k.digit9Key.wasPressedThisFrame)) return false;
        if (jump>0 || voyage.Busy) { Tell(pass.wait); return true; }
        int near=Array.FindIndex(sufe.events,e=>AtDayStop(e) && sufe.Blocked(e)==null);
        if (near>=0) sufe.cursor=near;
        Turn(Page.SufeDay);
        return true;
    }

    void DayInput(Keyboard k)
    {
        if (ui.Hit(DayClose) || k!=null && (k.escapeKey.wasPressedThisFrame || k.digit9Key.wasPressedThisFrame))
        {
            Turn(Page.Walking);
            return;
        }
        bool confirm=ui.Hit(DayAction) || k!=null && k.enterKey.wasPressedThisFrame;
        if (sufe.Over)
        {
            if (confirm) sufe.Reset();
            return;
        }
        int n=sufe.events.Length;
        if (k!=null && k.upArrowKey.wasPressedThisFrame) sufe.cursor=(sufe.cursor+n-1)%n;
        if (k!=null && k.downArrowKey.wasPressedThisFrame) sufe.cursor=(sufe.cursor+1)%n;
        for (int i=0;i<n;i++) if (ui.Hit(DayRow(i))) sufe.cursor=i;
        if (!confirm) return;
        var e=sufe.events[sufe.cursor];
        if (sufe.Blocked(e)!=null) return;
        if (!AtDayStop(e))
        {
            WalkToSufe(e.place);
            return;
        }
        sufe.done.Add(e.id);
        sufe.spent+=e.cost;
        sufe.news=e.after;
        sound.Pick(true);
    }

    void WalkToSufe(CampusSheet.Site place)
    {
        Turn(Page.Walking);
        supper.Stop();
        trail.Cancel();
        target=null;
        goingToGame=false;
        if (trail.Aim(place.Door))
        {
            target=place;
            followRoad=true;
        }
        else Tell(W.blocked);
    }

    void DrawDay()
    {
        ui.Dim();
        ui.Tab(new Rect(223,70,834,578),PaperWhite);
        ui.Text("上财一日账本",new Rect(268,90,230,56),28,Seal);
        ui.Text($"空课 {sufe.slots-sufe.done.Count} 格     零钱 {sufe.cash-sufe.spent} 元",
            new Rect(690,98,317,39),19,Navy);
        string action;
        if (sufe.Over)
        {
            var end=Array.Find(sufe.endings,f=>Array.TrueForAll(f.when,sufe.done.Contains));
            ui.Text(end.title,new Rect(258,212,764,68),34,Seal);
            ui.Text(end.text,new Rect(291,295,698,102),19,Navy);
            action="新的一天";
        }
        else
        {
            for (int i=0;i<sufe.events.Length;i++)
            {
                var row=sufe.events[i];
                var price=row.cost>0 ? row.cost+" 元" : "免费";
                ui.Button(row.place.title+"    ·    "+row.task+"      "+(sufe.Blocked(row)??price),DayRow(i),i==sufe.cursor,17);
            }
            var e=sufe.events[sufe.cursor];
            action=sufe.Blocked(e) ?? (AtDayStop(e) ? "记一笔 · "+e.task : "步行前往 · "+e.place.title);
        }
        ui.Text(sufe.news??"每件事占一格空课。到场按 9 记账，离校后重置。",new Rect(235,142,810,39),16,Navy);
        ui.Button("返回校园",DayClose);
        ui.Button(action,DayAction,true);
        ui.Text("↑ ↓ 选择      Enter 确认      每次到校重新开始",new Rect(250,594,780,36),15,Rust);
    }
}
