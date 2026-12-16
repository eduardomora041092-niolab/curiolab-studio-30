"""Offline dry-run tests of the YouTube deferred queue (owner, 2026-12-15). Run: python3 pipeline/test_yt_deferred.py <repo>
No Buffer call: the times below were copied from the fresh Buffer reads of 2026-12-15 18:57 ET (YouTube channel
6ad73b1a778b240e2f677dbf, list_posts sent/scheduled/error). Works on a temporary copy of the repo."""
import sys, os, shutil, tempfile, json, datetime as dt
SRC = os.path.abspath(sys.argv[1]); TMP = tempfile.mkdtemp(prefix="curiolab_ytdef_")
shutil.copytree(SRC, f"{TMP}/r", ignore=shutil.ignore_patterns(".git", "out", "work"))
if os.path.exists(f"{TMP}/r/pipeline/yt_hold.json"): os.remove(f"{TMP}/r/pipeline/yt_hold.json")   # tests start without a hold
sys.path.insert(0, f"{TMP}/r/pipeline"); import daily as D, queue_editorial as QE
Z = lambda s: dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
YT = D.CHANNELS["youtube"]; res = {}
def node(pid, status, due, sent=None, title=None):
    return {"id": pid, "status": status, "channelId": YT, "dueAt": due, "sentAt": sent,
            "assets": [{"video": {"title": title or f"{pid}.mp4", "durationMs": 26000}}]}
# --- real history: the rule explains the Buffer rejections (rolling 24 h, not calendar day)
hist = [node("109", "sent", "2026-12-09T14:00:00Z", "2026-12-09T14:04:19.609Z"), node("110", "sent", "2026-12-09T18:00:00Z", "2026-12-09T18:07:03.180Z"),
        node("111", "sent", "2026-12-10T14:00:00Z", "2026-12-10T14:04:29.723Z"), node("112", "sent", "2026-12-10T18:00:00Z", "2026-12-10T18:05:18.140Z")]
ev = [D.yt_event(n) for n in hist]
# 113 at its 09:00 slot (2026-12-11T14:00Z) collides with 111+112 -> Buffer rejected it
res["113_flagged"] = bool(D.yt_violations(ev + [(Z("2026-12-11T14:00:00Z"), Z("2026-12-11T14:15:00Z"), "113")], only="113"))
# --- fresh state 2026-12-15 18:57 ET
now = dt.datetime(2026, 12, 15, 19, 0, tzinfo=D.TZ)
fresh = [node("6b2039e5064341bc16d90951", "sent", "2026-12-14T18:48:05.198Z", "2026-12-14T18:48:06.604Z", "CurioLab_119.mp4"),
         node("6b2039edca9be59ed7c5a6f5", "sent", "2026-12-14T18:48:13.160Z", "2026-12-14T18:48:14.929Z", "CurioLab_120.mp4"),
         node("6b218c4d775bf43bef03a169", "sent", "2026-12-15T18:51:57.741Z", "2026-12-15T18:51:59.921Z", "CurioLab_121.mp4"),
         node("6b1df38f4e5641fbcc941614", "scheduled", "2026-12-16T14:00:00.000Z", None, "CurioLab_116_3D.mp4"),
         node("6b1f2ebc4e5641fbccf0f686", "scheduled", "2026-12-16T18:00:00.000Z", None, "CurioLab_123.mp4"),
         node("6b203baec797583a60ceda31", "scheduled", "2026-12-17T14:00:00.000Z", None, "CurioLab_124.mp4"),
         node("6b207efb48a3319c5506167c", "scheduled", "2026-12-17T18:00:00.000Z", None, "CurioLab_125.mp4")]
P, P123 = "6b1df38f4e5641fbcc941614", "6b1f2ebc4e5641fbccf0f686"
ev = [D.yt_event(n) for n in fresh]
col = D.yt_violations(ev)
res["123_collides_now"] = any(P123 in r and "6b218c4d775bf43bef03a169" in r and P in r for r in col)
res["pilot_ok_without_123"] = not D.yt_violations([e for e in ev if e[2] != P123], only=P)
rest = [e for e in ev if e[2] != P123]
c1415 = dt.datetime(2026, 12, 16, 14, 15, tzinfo=D.TZ)
res["candidate_1415ET_collides_with_124"] = any("6b203baec797583a60ceda31" in r for r in D.yt_violations(rest + [(c1415, c1415 + dt.timedelta(minutes=15), P123)], only=P123))
first = D.yt_deferred_slot(Z("2026-12-16T18:00:00Z"), rest, now, P123)
res["123_first_safe"] = first.isoformat()
res["123_first_safe_expected"] = first.isoformat() == "2026-12-18T09:30:00-05:00"
after = rest + [(first, first + dt.timedelta(minutes=15), P123)]
res["no_collision_after_move"] = D.yt_violations(after) == []
s122 = D.yt_deferred_slot(D.platform_due("122", "youtube"), after, now, "122")
res["122_slot"] = s122.isoformat(); res["122_never_before_pilot"] = s122 > Z("2026-12-16T14:15:00Z")
# --- planner: missing YouTube 122 is created customScheduled (never shareNow) at the safe slot; TikTok untouched
st = D.state(); cal = {r["id"]: r for r in D.load(D.CAL) if D.in_season(r["id"])}
moved = [dict(n) for n in fresh]
for n in moved:
    if n["id"] == P123: n["dueAt"] = "2026-12-18T14:30:00.000Z"
errs = [node("6b1ddccfbee0e9daaeab7f46", "error", "2026-12-15T18:00:00.000Z", None, "CurioLab_122.mp4")]
data = {"account": {"organizations": [{"organizationId": D.ORG, "limits": {"scheduledPosts": 10}}]},
        "open": {"edges": [{"node": n} for n in moved if n["status"] == "scheduled"]},
        "errors": {"edges": [{"node": n} for n in errs]}, "recent": {"edges": [{"node": n} for n in moved + errs]}}
D.now_local = lambda: now
plan = QE.plan_queue(data, st, cal, now)
yt = [c for c in plan["create"] if c["platform"] == "youtube"]
res["plan_yt"] = [(c["id"], c["mode"], c["dueAt"]) for c in yt]
res["plan_yt_never_sharenow"] = all(c["mode"] == "customScheduled" for c in yt)
res["plan_122_matches_dryrun"] = any(c["id"] == "122" and c["dueAt"] == s122.isoformat() for c in yt)
res["plan_tt_unchanged"] = all(c["dueAt"] == D.caption(c["id"], now, "tiktok")["dueAt"] for c in plan["create"] if c["platform"] == "tiktok")
res["plan_no_collision_warning"] = not any(w.startswith("COLISIÓN YT") for w in plan["warnings"])
# duplicates only by reconciliation: a video with a sent YouTube post is never re-created
dup = [dict(n) for n in moved] + [node("6b1c449f493a6639d48cdf1c", "sent", "2026-12-11T18:44:47.763Z", "2026-12-11T18:44:49.364Z", "CurioLab_113.mp4")]
data["recent"]["edges"] = [{"node": n} for n in dup + errs]
plan2 = QE.plan_queue(data, D.state(), cal, now)
res["sent_113_not_recreated"] = not any(c["id"] == "113" and c["platform"] == "youtube" for c in plan2["create"])
# missing data -> YouTube deferred, nothing written for YouTube
bad = [dict(n) for n in moved]; bad[2]["sentAt"] = None
data["recent"]["edges"] = [{"node": n} for n in bad + errs]
plan3 = QE.plan_queue(data, D.state(), cal, now)
res["missing_data_defers_youtube"] = not any(c["platform"] == "youtube" for c in plan3["create"])
# a new Buffer rejection holds YouTube writes (no instant retry) until reviewed
D.save(QE.YT_HOLD, {"since": now.isoformat(), "video": "122", "msg": "Limit reached (test)"})
data["recent"]["edges"] = [{"node": n} for n in moved + errs]
plan4 = QE.plan_queue(data, D.state(), cal, now)
res["hold_blocks_youtube"] = not any(c["platform"] == "youtube" for c in plan4["create"])
os.remove(QE.YT_HOLD)
ok = all(v for k, v in res.items() if isinstance(v, bool))
print(json.dumps({"ok": ok, **res}, ensure_ascii=False, indent=1)); shutil.rmtree(TMP); sys.exit(0 if ok else 1)
