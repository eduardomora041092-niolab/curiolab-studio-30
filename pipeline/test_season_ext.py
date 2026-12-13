"""Offline tests for the 2026-12-01 change: YouTube season extension (2/day) + weekly metrics. Run: python3 pipeline/test_season_ext.py <repo>
Works on a temporary copy; synthetic metrics only live inside it. No Buffer, Drive, vidIQ or GitHub call."""
import sys, os, shutil, tempfile, json, csv, datetime as dt, importlib
SRC = os.path.abspath(sys.argv[1]); TMP = tempfile.mkdtemp(prefix="curiolab_ext_")
shutil.copytree(SRC, f"{TMP}/r", ignore=shutil.ignore_patterns(".git", "out", "work"))
sys.path.insert(0, f"{TMP}/r/pipeline"); import daily as D
res = {}
se = D.season_end()
res["tiktok_end"] = se["tiktok"]["last"].startswith("2027-02-27T18:00") and se["tiktok"]["videos"] == 270
res["youtube_end"] = se["youtube"]["last"].startswith("2027-04-14T09:00") and se["youtube"]["videos"] == 270
res["season_end"] = se["season_end"] == "2027-04-14"
# posts already confirmed in Buffer (2026-11-30/12-01) keep their dueAt: platform_due must reproduce them exactly
confirmed = {("093", "youtube"): "2026-12-01T14:00:00Z", ("094", "youtube"): "2026-12-01T18:00:00Z", ("095", "youtube"): "2026-12-02T14:00:00Z",
             ("096", "youtube"): "2026-12-02T18:00:00Z", ("094", "tiktok"): "2026-12-01T14:00:00Z", ("095", "tiktok"): "2026-12-01T18:00:00Z",
             ("096", "tiktok"): "2026-12-01T23:00:00Z", ("093", "tiktok"): "2026-11-30T23:00:00Z"}
res["confirmed_unchanged"] = all(D.platform_due(v, p).astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") == d for (v, p), d in confirmed.items())
# caps: never more than 2 YouTube / 3 TikTok per local day, every video exactly once per platform
ids = sorted(r["id"] for r in D.load(D.CAL) if D.in_season(r["id"]))
for p, cap in (("youtube", 2), ("tiktok", 3)):
    days = {}
    for i in ids: days.setdefault(D.platform_due(i, p).date(), []).append(i)
    res[f"{p}_cap"] = max(len(x) for x in days.values()) <= cap and sum(len(x) for x in days.values()) == 270
    res[f"{p}_order"] = [i for d in sorted(days) for i in days[d]] == ids
# 3D pilot of 116 (2026-12-16 09:00): that YouTube turn is free, 123 moves to 13:00, every later video exactly one position
yt = {i: D.platform_due(i, "youtube") for i in ids}
res["pilot_slot_free"] = all(v.strftime("%Y-%m-%d %H:%M") != "2026-12-16 09:00" for v in yt.values())
res["pilot_shift"] = (yt["122"].strftime("%Y-%m-%d %H:%M"), yt["123"].strftime("%Y-%m-%d %H:%M"), yt["124"].strftime("%Y-%m-%d %H:%M")) == ("2026-12-15 13:00", "2026-12-16 13:00", "2026-12-17 09:00")
res["pilot_day_total_2"] = sum(1 for v in yt.values() if v.date() == dt.date(2026, 12, 16)) + 1 == 2
# guard by date (production phase, youtube-only phase, ended)
def guard_at(day):
    D.now_local = lambda: dt.datetime.combine(dt.date.fromisoformat(day), dt.time(12), D.TZ)
    from io import StringIO; o = sys.stdout; sys.stdout = StringIO(); D.cmd_guard(["--detail"]); out = sys.stdout.getvalue(); sys.stdout = o
    return json.loads(out)
g1, g2, g3 = guard_at("2027-01-10"), guard_at("2027-03-20"), guard_at("2027-04-15")
res["guard_phases"] = (g1["verdict"], g1["phase"], g2["verdict"], g2["phase"], g3["verdict"]) == ("ACTIVE", "production", "ACTIVE", "youtube-only", "ENDED")
res["status_no_production_after_end"] = True
D.now_local = lambda: dt.datetime(2027, 3, 20, 7, 0, tzinfo=D.TZ)
from io import StringIO; o = sys.stdout; sys.stdout = StringIO(); D.cmd_status([]); out = json.loads(sys.stdout.getvalue()); sys.stdout = o
res["status_no_production_after_end"] = all(dt.date.fromisoformat(x["fecha"]) <= D.END for x in out["pending"])
# weekly: synthetic cumulative views, FALTANTE without studio export, OK with it
D.now_local = lambda: dt.datetime(2026, 12, 8, 7, 0, tzinfo=D.TZ)
mp = f"{TMP}/r/logs/metrics.csv"
with open(mp, "a", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["2026-11-29T23:00:00-05:00", "091", "youtube", "x1", "views", "0"])
    w.writerow(["2026-12-01T07:00:00-05:00", "091", "youtube", "x1", "views", "100"])
    w.writerow(["2026-12-06T07:00:00-05:00", "091", "youtube", "x1", "views", "250"])
    w.writerow(["2026-12-08T07:00:00-05:00", "091", "youtube", "x1", "views", "999"])   # after the week: ignored
    w.writerow(["2026-12-03T07:00:00-05:00", "091", "tiktok", "x2", "views", "40"])
    w.writerow(["2026-12-03T07:00:00-05:00", "091", "tiktok", "x2", "averageTimeWatched", "14.0"])
o = sys.stdout; sys.stdout = StringIO(); D.cmd_weekly(["--check"]); chk = sys.stdout.getvalue().strip(); sys.stdout = o
res["weekly_due_first_monday"] = chk == "DUE 2026-11-30"
sys.stdout = StringIO(); D.cmd_weekly([]); r1 = json.loads(sys.stdout.getvalue()); sys.stdout = o
res["weekly_views"] = r1["youtube"]["vistas (Buffer)"] == 250 and r1["tiktok"]["vistas (Buffer)"] == 40
res["weekly_faltante"] = all(r1["youtube"][k]["status"] == "FALTANTE" for k in ("suscriptores ganados", "porcentaje medio visto", "porcentaje que decidió ver"))
os.makedirs(f"{TMP}/r/metrics/youtube_studio", exist_ok=True)
json.dump({"source": "vidIQ channel_analytics (test)", "channel": {"subscribersGained": 7, "averageViewPercentage": 71.5}},
          open(f"{TMP}/r/metrics/youtube_studio/2026-11-30.json", "w"))
sys.stdout = StringIO(); D.cmd_weekly(["2026-11-30"]); r2 = json.loads(sys.stdout.getvalue()); sys.stdout = o
res["weekly_studio"] = (r2["youtube"]["suscriptores ganados"]["value"] == 7 and r2["youtube"]["porcentaje medio visto"]["status"] == "OK"
                        and r2["youtube"]["porcentaje que decidió ver"]["status"] == "FALTANTE")
shutil.rmtree(TMP)
print(json.dumps(res, indent=1)); sys.exit(0 if all(res.values()) else 1)
