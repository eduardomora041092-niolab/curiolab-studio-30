"""Offline regression for native YouTube migration. Uses a disposable copy, never real observations."""
import copy
import datetime as dt
import json
import os
import shutil
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

SRC = Path(sys.argv[1]).resolve()
with tempfile.TemporaryDirectory(prefix="curiolab-studio-test-") as tmp:
    R = Path(tmp) / "repo"
    shutil.copytree(SRC, R, ignore=shutil.ignore_patterns(".git", "out", "work", "models", "__pycache__", "buffer"))
    sys.path.insert(0, str(R / "pipeline"))
    import daily as D
    import queue_editorial as Q
    import studio_direct as S
    now = dt.datetime(2026,12,24,18,45,tzinfo=D.TZ)
    cal = {r["id"]: r for r in D.load(D.CAL)}
    st = D.state()
    fresh = ["130","131","132"]
    for vid in fresh:
        v = st["videos"][vid]
        v["posts"] = {"tiktok": {"post_id": f"tt-{vid}", "status":"sent"}}
        v["media_url"] = f"https://example.invalid/{vid}.mp4"
        v["qa"] = {"all_pass":True,"duration_s":26.0}
        v["estado"] = "PRODUCED"
    focus = {vid:cal[vid] for vid in fresh}
    # 1: old snapshot and hold cannot enable any YouTube writes; TikTok planning is stable.
    def node(pid, ch, vid, status):
        return {"id": pid, "channelId": ch, "status": status, "dueAt": "2026-12-25T14:00:00+00:00",
            "sentAt": None,"assets":[{"video":{"title":f"CurioLab_{vid}.mp4","durationMs":26000}}]}
    def snapshot(ns):
        lst=lambda a:{"edges":[{"node":n} for n in a]}
        return {"account":{"organizations":[{"id":D.ORG,"limits":{"scheduledPosts":10}}]},
                "open":lst([n for n in ns if n["status"]=="scheduled"]),
                "recent":lst(ns),"errors":lst([n for n in ns if n["status"]=="error"])}
    base=copy.deepcopy(st); base["videos"]["132"]["posts"]={}
    snap=snapshot([node("bad1",D.CHANNELS["youtube"],"130","error"),
                   node("bad2",D.CHANNELS["youtube"],"130","error")])
    p1=Q.plan_queue(snap,copy.deepcopy(base),focus,now)
    assert not any(c["platform"]=="youtube" for c in p1["create"])
    assert [c["id"] for c in p1["create"] if c["platform"]=="tiktok"]==["132"]
    assert any(w["id"]=="130" and "Studio" in w["reason"] for w in p1["waiting"])
    assert not p1["blocked"],p1["blocked"]
    os.remove(Q.YT_HOLD)
    p2=Q.plan_queue(snap,copy.deepcopy(base),focus,now)
    assert p1["create"]==p2["create"] and p1["waiting"]==p2["waiting"]
    # 2: old pre-create plan must be rejected even if still valid.
    D.save(Q.PLAN,{"for_create":True,"valid_until":"2099-01-01T00:00:00-05:00","create":[{"platform":"youtube"}]})
    proc=lambda *a:subprocess.run([sys.executable,str(R/"pipeline"/"daily.py"),*a],capture_output=True,text=True)
    denied=proc("create-next");assert denied.returncode==5 and "plan antiguo" in denied.stdout,denied.stdout
    denied=proc("record","130","youtube","bad","scheduled");assert denied.returncode==5
    # 3: planner covers 39 without reuploads; verify day cap and sequence.
    plan=S.pending(st,cal,now)
    assert [x["id"] for x in plan[:39]]==[str(i) for i in range(130,169)]
    assert max(Counter(x["scheduled_at"][:10] for x in plan).values())==2
    assert plan[0]["scheduled_at"]=="2026-12-25T09:00:00-05:00"
    assert plan[38]["scheduled_at"]=="2027-01-13T09:00:00-05:00"
    # 4: record scheduled correctly and archive original; reimport same observation idempotently.
    def row(vid,pid,at):
        return {"id":vid,"youtube_id":pid,"channel_id":D.STUDIO["channel_id"],
                "title":cal[vid]["titulo"],"source":"YouTube Studio","status":"scheduled",
                "verified_at":now.isoformat(),"scheduled_at":at}
    r1=row("130","Fixture0001","2026-12-25T09:00:00-05:00")
    r2=row("131","Fixture0002","2026-12-25T13:00:00-05:00")
    r3=row("132","Fixture0003","2026-12-25T18:00:00-05:00")
    D.save(D.STATE,st)
    fixture=Path(tmp)/"synthetic.json";fixture.write_text(json.dumps([r1,r2]))
    run=proc("studio-record",str(fixture));assert run.returncode==0,run.stdout+run.stderr
    x=D.state(); assert x["videos"]["130"]["posts"]["youtube"]["status"]=="scheduled"
    assert x["videos"]["130"]["estado"]=="PRODUCED"
    assert x["videos"]["130"]["posts"]["tiktok"]==st["videos"]["130"]["posts"]["tiktok"]
    evidence=R/json.loads(run.stdout)["observation"]; assert evidence.read_bytes()==fixture.read_bytes()
    oldbytes=Path(D.STATE).read_bytes();assert proc("studio-record",str(fixture)).returncode==0
    assert Path(D.STATE).read_bytes()==oldbytes
    # 5: cap, duplicate ID, wrong channel, wrong title, schedule expiry, live prior ID replacement: all atomic refusal.
    for bad in (r3,dict(r3,youtube_id=r1["youtube_id"]),dict(r3,channel_id="wrong"),
                dict(r3,title="wrong"),dict(r3,scheduled_at="2026-12-24T15:00:00-05:00"),
                dict(r1,youtube_id="Fixture0099")):
        fixture.write_text(json.dumps([bad]))
        run=proc("studio-record",str(fixture));assert run.returncode==5,run.stdout+run.stderr
        assert Path(D.STATE).read_bytes()==oldbytes
    # 6: stale Buffer errors leave native record intact; genuine competing live row surfaces duplication.
    x=D.state()
    native=copy.deepcopy(x["videos"]["130"]["posts"]["youtube"])
    p=Q.plan_queue(snap,x,focus,now);assert x["videos"]["130"]["posts"]["youtube"]==native
    p=Q.plan_queue(snapshot([node("actual",D.CHANNELS["youtube"],"130","scheduled")]),x,focus,now)
    assert any(w.startswith("DUPLICADO") for w in p["warnings"]) and x["videos"]["130"]["posts"]["youtube"]==native
    # 7: explicit verified public updates same-ID native; old due date alone never turns scheduled to sent.
    x=D.state(); old=x["videos"]["130"]["posts"]["youtube"]
    later=dt.datetime(2026,12,26,10,0,tzinfo=D.TZ)
    assert old["status"]=="scheduled"
    public=dict(r1,status="sent",verified_at=later.isoformat(),published_date="2026-12-25")
    S.apply_rows([public],x,cal,later)
    assert x["videos"]["130"]["estado"]=="PUBLISHED"
    assert x["videos"]["130"]["posts"]["youtube"]["status"]=="sent"
    assert x["videos"]["131"]["posts"]["youtube"]["status"]=="scheduled"
    try:S.apply_rows([dict(r1,verified_at=later.isoformat())],x,cal,later)
    except ValueError:pass
    else:raise AssertionError("public downgrade permitted")
    # 8: expired scheduled/native reconcile by same ID; no duplicate proposal.
    result=S.pending(x,cal,later)
    assert not any(r["id"] in ("130","131") for r in result)
    # 9: editorial re-run restores recorded situated hypothesis even after key is removed.
    ed=D.load(Q.EDITORIAL); changed=copy.deepcopy(ed);changed["rules"].pop("hook_type")
    rules,why,ch=Q.compute_rules(ed["inputs"],changed,"169")
    assert rules["hook_type"]=="situada"
    assert changed["experiment"]["decision"]["result"]=="sin diferencia"
    D.save(Q.EDITORIAL,changed)
    r=proc("editorial");assert r.returncode==0,r.stdout+r.stderr
    e2=D.load(Q.EDITORIAL)
    assert e2["rules"]["hook_type"]=="situada"
    assert e2["experiment"]["decision"]==ed["experiment"]["decision"]
    # 10: production status must not render again because clone lacks local MP4.
    r=proc("status","--through","2026-12-25"); assert r.returncode==0
    p=json.loads(r.stdout)["pending"]
    assert not any("render" in o["needs"] for o in p if o["id"] in ("130","131","132"))
    # 11: guard keeps pending native season alive beyond reference date.
    D.now_local=lambda:dt.datetime(2027,5,1,9,0,tzinfo=D.TZ)
    from contextlib import redirect_stdout
    from io import StringIO
    o=StringIO()
    with redirect_stdout(o):D.cmd_guard(["--detail"])
    assert json.loads(o.getvalue())["phase"]=="youtube-only"
    # 12: weekly report distinguishes partial coverage.
    r=proc("weekly","2026-12-21"); assert r.returncode==0,r.stdout+r.stderr
    out=json.loads(r.stdout)["youtube"]; assert "PARCIAL" in out["cobertura"] and out["vistas (YouTube Studio)"]["status"]=="FALTANTE"
print("12 STUDIO DIRECT TESTS PASS")
