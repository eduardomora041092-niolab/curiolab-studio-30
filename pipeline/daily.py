"""CurioLab Studio 30 — daily orchestrator (deterministic parts of the pipeline).

The scheduled Claude session follows RUNBOOK.md and calls these sub-commands; the steps that
need MCP connectors (Buffer, Drive) or judgement (writing scripts, checking visuals) are done by
Claude itself, and their results are written back here with `record` / `log`.

  python3 daily.py guard [--detail]            -> ACTIVE | ENDED | WAITING (active until the LAST platform publishes the season)
  python3 daily.py season-end                  -> JSON: close date per platform (TikTok 3/day, YouTube 2/day) from the catalogue
  python3 daily.py weekly [MONDAY] [--check]   -> weekly report: views, subs gained, avg % viewed, % decided to watch (FALTANTE if no source)
  python3 daily.py status [--date YYYY-MM-DD]  -> JSON work list: due videos and what each still needs
  python3 daily.py render ID                   -> build + QA (template/build.py); marks PRODUCED if QA passes
  python3 daily.py host ID                     -> copies MP4 into media/, commits+pushes, verifies the public URL
  python3 daily.py caption ID                  -> JSON with caption text, YouTube title, scheduled time
  python3 daily.py record ID PLATFORM POST_ID STATUS [URL]   (failed create: record ID PLATFORM - failed "MSG")
  python3 daily.py lock acquire|check|release   -> run lock with owner token (see cmd_lock)
  python3 daily.py metrics FILE.json           -> appends Buffer per-post metrics to metrics.csv
  python3 daily.py log LEVEL MESSAGE           -> appends to logs/run_log.csv
  python3 daily.py export                      -> regenerates calendar CSV + manifest (MD/JSON)
  python3 daily.py stage NAME STATUS [MSG]     -> records a stage outcome of THIS run in pipeline/run_status.json
  python3 daily.py snapshot-links DIR          -> get_post calls needed for public links (MCP snapshot)
  python3 daily.py snapshot-query | queue SNAP.json | editorial | cycle   -> see queue_editorial.py
"""
import csv, datetime as dt, json, os, shutil, subprocess, sys
from zoneinfo import ZoneInfo

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TZ = ZoneInfo("America/New_York")
CONFIG_PATH = os.path.join(REPO, "pipeline", "config.json")
SEASON = (json.load(open(CONFIG_PATH)).get("season") or {}) if os.path.exists(CONFIG_PATH) else {}
# Active season window (season 2: 2026-11-30 .. 2027-02-27, ids 091..360, hard cap 270 videos). Season 1 was 001..090.
START = dt.date.fromisoformat(SEASON.get("start", "2026-10-20")); END = dt.date.fromisoformat(SEASON.get("end", "2026-11-18"))
FIRST_ID, LAST_ID = SEASON.get("first_id", "001"), SEASON.get("last_id", "090"); MAX_VIDEOS = SEASON.get("max_videos", 90)

def in_season(vid):
    return FIRST_ID <= vid <= LAST_ID
STATE = f"{REPO}/pipeline/state.json"
CAL = f"{REPO}/calendar/calendar.json"
CHANNELS = {"youtube": "6ad73b1a778b240e2f677dbf", "tiktok": "6ad739bd778b240e2f677654"}
ORG = "6ad737f3bb7377f2534a518d"
SLOT_TIMES = {1: "09:00", 2: "13:00", 3: "18:00"}   # local publish times per daily slot
CONFIG = f"{REPO}/pipeline/config.json"
TRANSITION = (json.load(open(CONFIG_PATH)).get("transition_3d") or {}) if os.path.exists(CONFIG_PATH) else {}

MAX_NEW_PER_RUN = 3   # at most 3 new videos (one calendar day) produced per run

def now_local():
    return dt.datetime.now(TZ)

def load(p, default=None):
    return json.load(open(p)) if os.path.exists(p) else default

def save(p, obj):
    tmp = p + ".tmp"; json.dump(obj, open(tmp, "w"), ensure_ascii=False, indent=1); os.replace(tmp, p)

def state():
    st = load(STATE)
    if st is not None:
        for r in load(CAL):   # season-2 calendar rows appended after state.json was created
            st["videos"].setdefault(r["id"], {"estado": r["estado"], "posts": {}, "qa": None, "media_url": None, "errors": []})
    if st is None:
        st = {"videos": {r["id"]: {"estado": r["estado"], "posts": {}, "qa": None, "media_url": None, "errors": []} for r in load(CAL)}}
    return st

def log(level, msg):
    os.makedirs(f"{REPO}/logs", exist_ok=True); p = f"{REPO}/logs/run_log.csv"; new = not os.path.exists(p)
    with open(p, "a", newline="") as fh:
        w = csv.writer(fh)
        if new: w.writerow(["timestamp_local", "level", "message"])
        w.writerow([now_local().isoformat(timespec="seconds"), level, msg])

RUN_STATUS = f"{REPO}/pipeline/run_status.json"
STAGE_STATES = ("PASS", "FAIL", "BLOCKED", "PENDING", "SKIP")

def stage(name, status, msg=""):
    """Outcome of one stage of THIS run (reset by `lock acquire`). `cycle` derives the run verdict from it: production
    alone never makes a run complete — reconcile, metrics, pre-create, scheduling and confirm must all PASS."""
    assert status in STAGE_STATES, status
    rs = load(RUN_STATUS, None) or {"run_id": None, "started": now_local().isoformat(timespec="seconds"), "stages": {}}
    rs["stages"][name] = {"status": status, "msg": msg, "at": now_local().isoformat(timespec="seconds")}
    save(RUN_STATUS, rs); log("INFO" if status in ("PASS", "SKIP") else "ERROR" if status in ("FAIL", "BLOCKED") else "WARN", f"etapa {name}: {status} {msg}".strip())

def cmd_stage(args):
    stage(args[0], args[1], " ".join(args[2:]))

def season_end():
    """Last publish time per platform for the season catalogue (091..360), from platform_due: TikTok = calendar slots
    (3/day, ends with production on season.end); YouTube = its own 2/day sequence (extension authorised 2026-12-01)."""
    ids = sorted(r["id"] for r in load(CAL) if in_season(r["id"]))
    out = {}
    for plat in CHANNELS:
        dues = [platform_due(i, plat) for i in ids]
        last = max(dues)
        out[plat] = {"videos": len(ids), "first": min(dues).isoformat(), "last": last.isoformat(),
                     "last_id": ids[dues.index(last)], "per_day": (YT_DAILY.get("max") if plat == "youtube" else 3)}
    if STUDIO.get("enabled"):
        cfg = STUDIO
        n = sum(1 for k in ids if k >= cfg["from_id"])
        day = dt.date.fromisoformat(cfg["start_date"]) + dt.timedelta(days=(n-1) // cfg["max_daily"])
        out["youtube"]["studio_target_last"] = dt.datetime.combine(day, dt.time.fromisoformat(cfg["slots"][(n-1) % cfg["max_daily"]]), TZ).isoformat()
        out["youtube"]["studio_target_note"] = "proyección con 2/día; fechas reales en Studio, puede retrasarse"
    out["production_end"] = END.isoformat()
    out["season_end"] = max(dt.datetime.fromisoformat(out[p]["last"]) for p in CHANNELS).date().isoformat()
    if STUDIO.get("enabled"):
        out["season_end"] = max(out["season_end"], out["youtube"]["studio_target_last"][:10])
    return out

def cmd_season_end(_):
    print(json.dumps(season_end(), ensure_ascii=False, indent=1))

def cmd_guard(args):
    """ACTIVE until the LAST platform has published the whole season: production stops on season.end (no calendar date
    is later), TikTok ends with it, YouTube keeps publishing the produced backlog at 2/day until its own close date."""
    today = now_local().date()
    st = state()
    ids = [k for k in st["videos"] if in_season(k)]
    done = bool(ids) and all(st["videos"][k]["estado"] == "PUBLISHED" for k in ids)
    last = dt.date.fromisoformat(season_end()["season_end"])
    verdict = "ENDED" if done or (today > last and not STUDIO.get("enabled")) else ("WAITING" if today < START else "ACTIVE")
    if args and args[0] == "--detail":
        phase = "production" if today <= END else "youtube-only"
        print(json.dumps({"verdict": verdict, "phase": phase if verdict == "ACTIVE" else None, "today": today.isoformat(),
                          "production_end": END.isoformat(), "season_end": last.isoformat()}, ensure_ascii=False)); return
    print(verdict)

def published_platforms(v):
    return sorted(p for p, x in v["posts"].items() if x.get("status") in ("sent", "scheduled", "sending"))

def cmd_status(args):
    if TRANSITION.get("enabled"):
        print(json.dumps({"pending": [], "transition": "3D: catálogo anterior archivado; no generar ni programar voces, imágenes o vídeos."}, ensure_ascii=False)); return
    # default: everything due through TOMORROW (one day of production slack); publishing respects the Buffer limit
    day = dt.date.fromisoformat(args[1]) if len(args) > 1 and args[0] in ("--date", "--through") else now_local().date() + dt.timedelta(days=1)
    cal = {r["id"]: r for r in load(CAL)}; st = state(); out = []
    season_ids = [k for k in cal if in_season(k)]
    if len(season_ids) > MAX_VIDEOS:   # hard cap of the season (270): never plan more than authorised
        print(f"BLOCKED: calendario con {len(season_ids)} vídeos en la temporada > tope {MAX_VIDEOS}"); sys.exit(3)
    for vid, r in cal.items():
        if not in_season(vid) or dt.date.fromisoformat(r["fecha"]) > day or dt.date.fromisoformat(r["fecha"]) > END: continue
        v = st["videos"].setdefault(vid, {"estado": "PLANNED", "posts": {}, "qa": None, "media_url": None, "errors": []})
        missing = [p for p in CHANNELS if p not in published_platforms(v)]
        if not missing: continue
        spec = os.path.exists(f"{REPO}/template/videos/v{vid}.py")
        mp4 = os.path.exists(f"{REPO}/out/CurioLab_{vid}.mp4")
        if not spec and sum(1 for o in out if "spec" in o["needs"]) >= MAX_NEW_PER_RUN: continue
        out.append({"id": vid, "fecha": r["fecha"], "slot": r["slot"], "titulo": r["titulo"], "categoria": r["categoria"],
                    "gancho": r["gancho"], "concepto_visual": r["concepto_visual"], "estado": v["estado"],
                    "brazo": r.get("brazo"), "tipo_gancho": r.get("tipo_gancho"), "ficha": {k: r.get(k) for k in ("cambio", "respaldo", "evidencia", "metrica")},
                    "needs": [n for n, c in (("spec", not spec), ("render", not ((mp4 or v.get("media_url")) and v["qa"] and v["qa"]["all_pass"])),
                                             ("host", not v["media_url"]), ("publish", True)) if c],
                    "missing_platforms": missing, "overdue": dt.date.fromisoformat(r["fecha"]) < day})
    ed = load(f"{REPO}/pipeline/editorial.json", {}) or {}
    print(json.dumps({"date": day.isoformat(), "editorial_rules": ed.get("rules"), "editorial_reasons": ed.get("reasons"),
                      "pending": out}, ensure_ascii=False, indent=1))

def cmd_render(args):
    vid = args[0]; spec = f"{REPO}/template/videos/v{vid}.py"
    r = subprocess.run([sys.executable, f"{REPO}/template/build.py", spec], capture_output=True, text=True)
    print(r.stdout[-3000:]); print(r.stderr[-3000:], file=sys.stderr)
    qa = load(f"{REPO}/work/{vid}/qa.json")
    st = state(); v = st["videos"][vid]
    if r.returncode != 0 or not qa:
        v["errors"].append(f"{now_local().isoformat(timespec='seconds')} render failed rc={r.returncode}")
        save(STATE, st); log("ERROR", f"{vid} render failed"); sys.exit(1)
    v["qa"] = {k: qa[k] for k in ("all_pass", "duration_s", "lufs", "checks")}
    # editorial rules derived from metrics (pipeline/editorial.json); they apply from rules.applies_from onwards
    import importlib.util, queue_editorial as QE
    sp = importlib.util.spec_from_file_location("spec", spec); mod = importlib.util.module_from_spec(sp); sp.loader.exec_module(mod)
    ok, info = QE.editorial_check(vid, mod.LINES, qa["duration_s"], spec=mod)
    if ok is not None:
        v["qa"]["editorial"] = info; v["qa"]["editorial_pass"] = ok
        qa["editorial"] = info; qa["all_pass"] = qa["all_pass"] and ok; v["qa"]["all_pass"] = qa["all_pass"]
        json.dump(qa, open(f"{REPO}/work/{vid}/qa.json", "w"), ensure_ascii=False, indent=1)
        print(f"EDITORIAL {'PASS' if ok else 'FAIL'} {json.dumps(info, ensure_ascii=False)}")
    ev = f"{REPO}/evidence/{vid}"; os.makedirs(ev, exist_ok=True)   # evidence kept in the repo
    for f in ("qa.json", "segs.json", "final_sheet.png", "preview_sheet.png"):
        if os.path.exists(f"{REPO}/work/{vid}/{f}"): shutil.copy2(f"{REPO}/work/{vid}/{f}", f"{ev}/{f}")
    if qa["all_pass"] and v["estado"] == "PLANNED": v["estado"] = "PRODUCED"
    save(STATE, st); log("INFO" if qa["all_pass"] else "ERROR", f"{vid} QA all_pass={qa['all_pass']}")
    stage(f"production_{vid}", "PASS" if qa["all_pass"] else "FAIL", f"{qa['duration_s']} s")
    sys.exit(0 if qa["all_pass"] else 2)

def cmd_host(args):
    """Publish the MP4 as a one-file orphan branch `media-NNN` (no fetch needed, clone of main stays small)
    and verify the public raw URL serves the exact file size."""
    vid = args[0]; cfg = load(CONFIG, {}); repo_url = cfg.get("repo_url"); base = cfg.get("media_raw_base")
    if not repo_url or not base:
        print("BLOCKED: pipeline/config.json needs repo_url and media_raw_base"); sys.exit(3)
    src = f"{REPO}/out/CurioLab_{vid}.mp4"; size = os.path.getsize(src)
    branch = f"media-{vid}"; url = f"{base.rstrip('/')}/{branch}/CurioLab_{vid}.mp4"
    def verify():
        h = subprocess.run(["curl", "-sSIL", "--max-time", "30", url], capture_output=True, text=True).stdout.lower()
        return " 200" in h and f"content-length: {size}" in h
    if not verify():
        tmp = f"/tmp/curiolab_media_{vid}"; shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
        g = lambda *a: subprocess.run(["git", "-C", tmp, *a], check=True, capture_output=True, text=True)
        g("init", "-q"); g("checkout", "-q", "--orphan", branch); shutil.copy2(src, f"{tmp}/CurioLab_{vid}.mp4")
        g("add", f"CurioLab_{vid}.mp4")
        g("-c", "user.name=CurioLab bot", "-c", "user.email=noreply@anthropic.com", "commit", "-qm", f"media CurioLab_{vid}.mp4")
        g("push", "-q", "-f", repo_url, f"{branch}:refs/heads/{branch}")
        for _ in range(18):
            if verify(): break
            subprocess.run(["sleep", "10"])
    st = state()
    if verify():
        st["videos"][vid]["media_url"] = url; save(STATE, st); log("INFO", f"{vid} hosted {url}"); print(url)
    else:
        log("ERROR", f"{vid} public URL not verified {url}"); print("FAILED " + url); sys.exit(1)

CTA_LINE = "¿Qué objeto o fenómeno quieres que expliquemos? Te leemos en comentarios."

STUDIO = (load(CONFIG_PATH, {}) or {}).get("youtube_studio") or {}

YT_DAILY = ((json.load(open(CONFIG_PATH)).get("youtube_daily") or {}) if os.path.exists(CONFIG_PATH) else {})

def calendar_due(r):
    return dt.datetime.combine(dt.date.fromisoformat(r["fecha"]), dt.time.fromisoformat(SLOT_TIMES[r["slot"]]), TZ)

def platform_due(vid, platform=None):
    """Publish time of a video on a platform. TikTok (and season 1) = calendar slot. YouTube from youtube_daily.from_id:
    Buffer only accepts youtube_daily.max Shorts per day, so YouTube follows its own sequence in calendar order: the k-th
    YouTube video since from_id goes to day START + k // max, slot youtube_daily.slots[k % max] (09:00, 13:00)."""
    cal = load(CAL); r = {x["id"]: x for x in cal}[vid]
    mx, frm = YT_DAILY.get("max"), YT_DAILY.get("from_id")
    if platform != "youtube" or not mx or not frm or vid < frm or not in_season(vid):
        return calendar_due(r)
    seq = sorted(x["id"] for x in cal if frm <= x["id"] <= LAST_ID)
    first_day = min(dt.date.fromisoformat(x["fecha"]) for x in cal if x["id"] == frm)
    k = seq.index(vid); slots = YT_DAILY.get("slots") or [1, 2]
    # extra_slots (e.g. the 3D pilot of 116 on 2026-12-16 09:00) take one YouTube turn: every video whose turn falls on or
    # after it moves exactly one position (authorised by the owner 2026-12-13). Applied in time order.
    for s in sorted(x["at"] for x in YT_DAILY.get("extra_slots") or []):
        at = dt.datetime.fromisoformat(s)
        idx = (at.date() - first_day).days * mx + [SLOT_TIMES[x] for x in slots].index(at.strftime("%H:%M"))
        if k >= idx: k += 1
    return dt.datetime.combine(first_day + dt.timedelta(days=k // mx), dt.time.fromisoformat(SLOT_TIMES[slots[k % mx]]), TZ)

# ---------------------------------------------------------------- YouTube deferred queue (owner, 2026-12-15)
# Buffer limits YouTube to `max_per_window` posts in any ROLLING 24 h window (not per calendar day): 113 and 115-122
# failed because 2 sends ~24 h earlier were still inside the window. Rule: for every run of max_per_window+1 consecutive
# YouTube posts (sent at sentAt, scheduled at [dueAt, dueAt+jitter]), last.earliest - first.latest >= window + margin.
# A YouTube post is never shareNow: it is customScheduled at the first safe slot >= max(platform_due, now + lead).
YT_DEFER = YT_DAILY.get("deferred_queue") or {}

def yt_event(n):
    """(earliest, latest, id) of a live YouTube post in a Buffer snapshot, or None when the data needed is missing."""
    j = dt.timedelta(minutes=YT_DEFER.get("jitter_min", 15))
    u = lambda s: dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
    if n["status"] == "sent":
        return (u(n["sentAt"]), u(n["sentAt"]), n["id"]) if n.get("sentAt") else None
    return (u(n["dueAt"]), u(n["dueAt"]) + j, n["id"]) if n.get("dueAt") else None

def yt_violations(events, only=None):
    """Runs of max_per_window+1 consecutive events that could fall inside one rolling window (dry-run collision check).
    `only`: report just the runs that contain that event id."""
    k = YT_DEFER.get("max_per_window", 2)
    need = dt.timedelta(hours=YT_DEFER.get("window_hours", 24), minutes=YT_DEFER.get("margin_min", 15))
    ev = sorted(events); out = []
    for i in range(len(ev) - k):
        run = ev[i:i + k + 1]
        if all(e[0] == e[1] for e in run): continue   # all already sent: history, nothing left to decide
        if run[-1][0] - run[0][1] < need and (only is None or only in [e[2] for e in run]):
            out.append([e[2] for e in run])
    return out

def yt_deferred_slot(earliest, events, now=None, cand_id="__new__"):
    """First slot >= earliest (and >= now + lead), on the grid and inside the allowed local hours, that adds no collision."""
    now = now or now_local(); grid = YT_DEFER.get("grid_min", 15)
    t = max(earliest, now + dt.timedelta(minutes=YT_DEFER.get("min_lead_min", 60))).astimezone(TZ)
    t = t.replace(second=0, microsecond=0); t += dt.timedelta(minutes=(-t.minute) % grid)
    h0, h1 = (dt.time.fromisoformat(x) for x in YT_DEFER.get("hours", ["09:00", "20:00"]))
    j = dt.timedelta(minutes=YT_DEFER.get("jitter_min", 15))
    for _ in range(int(YT_DEFER.get("search_days", 30) * 24 * 60 / grid)):
        if h0 <= t.time() <= h1 and not yt_violations(events + [(t, t + j, cand_id)], only=cand_id):
            return t
        t += dt.timedelta(minutes=grid)
    return None

def cmd_yt_dryrun(args):
    """yt-dryrun SNAPDIR [POST_ID [LOCAL_ISO ...]] -> dry-run collision check of the YouTube queue (writes nothing).
    With POST_ID: collisions of that scheduled post where it is, of each candidate time, and its first safe slot."""
    import queue_editorial as QE
    data = QE.read_snapshot([args[0]]); now = now_local(); j = dt.timedelta(minutes=YT_DEFER.get("jitter_min", 15))
    posts = {n["id"]: n for k in ("recent", "errors", "open") for n in QE.nodes(data, k)}
    yt = [n for n in posts.values() if n["channelId"] == CHANNELS["youtube"] and n["status"] != "error"]
    ev = [yt_event(n) for n in yt]
    out = {"now": now.isoformat(timespec="seconds"), "missing": [n["id"] for n, e in zip(yt, ev) if e is None],
           "events": [[e[0].astimezone(TZ).isoformat(timespec="minutes"), e[2]] for e in sorted(x for x in ev if x)],
           "collisions": yt_violations([e for e in ev if e])}
    if len(args) > 1:
        pid = args[1]; mv = posts[pid]; rest = [e for e in ev if e and e[2] != pid]
        cur = dt.datetime.fromisoformat(mv["dueAt"].replace("Z", "+00:00"))
        m = out["move"] = {"post_id": pid, "current": cur.astimezone(TZ).isoformat(),
                           "current_collisions": yt_violations(rest + [(cur, cur + j, pid)], only=pid) or "OK", "candidates": {}}
        for x in args[2:]:
            c = dt.datetime.fromisoformat(x).replace(tzinfo=TZ)
            m["candidates"][x] = yt_violations(rest + [(c, c + j, pid)], only=pid) or "OK"
        s = yt_deferred_slot(cur, rest, now, pid); m["first_safe"] = s.isoformat() if s else None
    print(json.dumps(out, ensure_ascii=False, indent=1))

def caption(vid, now=None, platform=None):
    r = {x["id"]: x for x in load(CAL)}[vid]
    tags = "#CurioLab #ComoFunciona #Curiosidades #Ciencia" if r["categoria"] == "Mecanismo" else "#CurioLab #Ciencia #Curiosidades #Naturaleza"
    ed = load(f"{REPO}/pipeline/editorial.json", {}) or {}
    rules = ed.get("rules", {}) or {}
    if rules.get("applies_from") and vid < rules["applies_from"] and ed.get("rules_before"):
        rules = ed["rules_before"]   # never retroactive: videos before applies_from keep the rules they were made with
    cta = bool(rules.get("caption_cta"))          # editorial rule R2 (metrics-driven)
    lead = "" if in_season(vid) and FIRST_ID >= "091" else f"{r['gancho']} "   # season 2: caption identical for both hook arms
    text = f"{lead}{r['titulo']}\n\nExplicado en menos de 35 segundos." + (f"\n\n{CTA_LINE}" if cta else "") + f"\n\n{tags} #Shorts"
    due = platform_due(vid, platform)
    # Calendar slot in the future -> scheduled for that slot (normal design). Slot already passed -> shareNow.
    # If a safety check denies an action, it is recorded and reported; it is never worked around.
    mode = "customScheduled" if due > (now or now_local()) + dt.timedelta(minutes=5) else "shareNow"
    # TikTok cover: frame where the whole first line (the hook question) is already on screen, instead of frame 0
    segs = load(f"{REPO}/evidence/{vid}/segs.json") or load(f"{REPO}/work/{vid}/segs.json")
    cover_ms = int(max(0.0, segs[0]["end"] - 0.15) * 1000) if segs else None
    return {"id": vid, "text": text, "youtube_title": r["titulo"][:100], "youtube_categoryId": "27",
            "asset_title": f"CurioLab_{vid}.mp4", "mode": mode, "dueAt": due.isoformat() if mode == "customScheduled" else None,
            "channels": CHANNELS, "organizationId": ORG, "editorial_cta": cta, "tiktok_cover_offset_ms": cover_ms}

def cmd_caption(args):
    print(json.dumps(caption(args[0], platform=args[1] if len(args) > 1 else None), ensure_ascii=False, indent=1))

def cmd_record(args):
    """record ID PLATFORM POST_ID STATUS [URL]; after a failed create_post: record ID PLATFORM - failed "MESSAGE"."""
    import queue_editorial as QE
    vid, platform, post_id, status = args[:4];
    if platform == "youtube" and STUDIO.get("enabled"):
        print("REFUSED: YouTube Studio nativo; usa studio-record para evidencia verificada."); sys.exit(5)
    url = args[4] if len(args) > 4 else ""
    warn = QE.record_result(vid, platform, post_id, status, url if status == "failed" else "")
    if warn: log("WARN", warn); print(f"WARN {warn}")
    if status == "failed":
        log("ERROR", f"create_post {vid} {platform} falló: {url}"); stage("scheduling", "FAIL", f"create_post {vid} {platform}: {url}")
        print(f"OK (fallo registrado; no se crean más posts de {platform} en este plan; la otra plataforma sigue)"); return
    st = state(); v = st["videos"][vid]
    v["posts"][platform] = {"post_id": post_id, "status": status, "url": url, "recorded": now_local().isoformat(timespec="seconds")}
    if all(v["posts"].get(p, {}).get("status") == "sent" for p in CHANNELS): v["estado"] = "PUBLISHED"
    save(STATE, st); log("INFO", f"{vid} {platform} {post_id} {status} {url}")

def norm_vid(x):
    """Video id as the 3-digit calendar string. Accepts the legacy metrics-due shape [id, durationMs]."""
    if isinstance(x, (list, tuple)): x = x[0] if x else None
    if isinstance(x, int): x = f"{x:03d}"
    return x if isinstance(x, str) and len(x) == 3 and x.isdigit() else None

def cmd_metrics(args):
    rows = json.load(open(args[0])); p = f"{REPO}/logs/metrics.csv"
    cal = {r["id"] for r in load(CAL)}; bad = []
    for r in rows:   # validate everything first: nothing is written if any row is malformed
        v = norm_vid(r.get("video_id"))
        if v is None or v not in cal or r.get("platform") not in CHANNELS or not r.get("post_id"): bad.append(r.get("video_id"))
        else: r["video_id"] = v
    if bad:
        print(f"ERROR: filas de métricas no válidas (video_id/platform/post_id): {bad}; no se escribe nada"); sys.exit(2)
    new = not os.path.exists(p)
    with open(p, "a", newline="") as fh:
        w = csv.writer(fh)
        if new: w.writerow(["captured_local", "video_id", "platform", "post_id", "metric", "value"])
        for r in rows:
            for m in r.get("metrics", []):
                w.writerow([now_local().isoformat(timespec="seconds"), r["video_id"], r["platform"], r["post_id"], m["type"], m["value"]])
    log("INFO", f"metrics appended for {len(rows)} posts"); stage("metrics", "PASS", f"{len(rows)} posts capturados")

SENT_AT = f"{REPO}/logs/sent_at.json"
BANDS = {"24h": (21, 45), "72h": (69, 93)}

def cmd_metrics_due(args):
    """metrics-due SNAP.json -> posts to capture now: first capture inside the ~24 h band (21–45 h) and inside the
    ~72 h band (69–93 h), plus the usual one-per-day capture. Also records each post's real sentAt in logs/sent_at.json."""
    import queue_editorial as QE
    snap = QE.read_snapshot([args[0]]); sent = load(SENT_AT, {}) or {}
    caps = {}
    if os.path.exists(f"{REPO}/logs/metrics.csv"):
        for r in csv.DictReader(open(f"{REPO}/logs/metrics.csv")): caps.setdefault(r["post_id"], set()).add(r["captured_local"])
    now = now_local(); due = []
    for n in QE.nodes(snap, "recent") + QE.nodes(snap, "open"):
        if n.get("status") != "sent" or not n.get("sentAt"): continue
        vid, _dur = QE.vid_of(n)   # vid_of returns (id, durationMs); only the id identifies the video
        if not vid: continue
        sa = dt.datetime.fromisoformat(n["sentAt"].replace("Z", "+00:00")); sent[n["id"]] = n["sentAt"]
        age = (now - sa).total_seconds() / 3600
        ages = [(dt.datetime.fromisoformat(c) - sa).total_seconds() / 3600 for c in caps.get(n["id"], ())]
        band = next((b for b, (lo, hi) in BANDS.items() if lo <= age <= hi and not any(lo <= a <= hi for a in ages)), None)
        today = any(dt.datetime.fromisoformat(c).date() == now.date() for c in caps.get(n["id"], ()))
        if band or (age >= 21 and not today):
            due.append({"video_id": vid, "platform": n.get("channelService") or ("youtube" if n["channelId"] == CHANNELS["youtube"] else "tiktok"),
                        "post_id": n["id"], "age_h": round(age, 1), "band": band})
    save(SENT_AT, sent); print(json.dumps(due, ensure_ascii=False, indent=1))
    stage("metrics", "PENDING" if due else "PASS", f"{len(due)} capturas pendientes" if due else "sin capturas pendientes")

GROUPS = [("001-012", "antes de reglas", "001", "012"), ("013-015", "R1+R2", "013", "015"),
          ("016-018", "R1+R2+R3", "016", "018"), ("019-027", "R1+R2+R3 + gancho_en_accion", "019", "027")]

def cmd_compare(args):
    """compare [24h|72h] -> per-video metrics at equal age. Shows the EXACT age of every measurement (hours since
    the real sentAt); the band only limits which captures qualify. 'prop. media vista' = average watch time /
    video duration (TikTok): an average share of the video watched, NOT the share of people who finished it."""
    import statistics
    band = args[0] if args else "24h"; lo, hi = BANDS[band]; centre = 72 if band == "72h" else 24
    sent = load(SENT_AT, {}) or {}; cal = {r["id"]: r for r in load(CAL)}; st = state()
    rows = {}
    for r in csv.DictReader(open(f"{REPO}/logs/metrics.csv")):
        if r["post_id"] not in sent: continue
        a = (dt.datetime.fromisoformat(r["captured_local"]) - dt.datetime.fromisoformat(sent[r["post_id"]].replace("Z", "+00:00"))).total_seconds() / 3600
        if lo <= a <= hi: rows.setdefault((r["video_id"], r["platform"], r["captured_local"]), {"age": a})[r["metric"]] = float(r["value"])
    best = {}
    for (v, p, c), m in rows.items():
        if (v, p) not in best or abs(m["age"] - centre) < abs(best[(v, p)]["age"] - centre): best[(v, p)] = m
    print(f"Captura más cercana a {centre} h dentro de {lo}-{hi} h. La antigüedad exacta de cada medición va en cada fila.")
    print("prop. media vista = visionado medio / duración del vídeo (NO es el % de personas que lo terminaron).")
    for name, rule, a, b in GROUPS:
        ids = [v for v in sorted(cal) if a <= v <= b]
        print(f"\n[{name}] {rule}")
        tt_prop, tt_watch, tt_views, yt_views = [], [], [], []
        for v in ids:
            t, y = best.get((v, "tiktok")), best.get((v, "youtube"))
            if not t and not y: continue
            d = (st["videos"][v].get("qa") or {}).get("duration_s")
            if t:
                pr = t.get("averageTimeWatched", 0) / d if d else None
                tt = f"TT medido a {t['age']:.1f} h: vistas {t.get('views',0):.0f}, visionado medio {t.get('averageTimeWatched',0):.2f} s, prop. media vista {pr:.0%}" if pr is not None else f"TT medido a {t['age']:.1f} h: vistas {t.get('views',0):.0f}"
                tt_views.append(t.get("views", 0)); tt_watch.append(t.get("averageTimeWatched", 0))
                if pr is not None: tt_prop.append(pr)
            else: tt = "TT sin medición en la franja"
            if y: yv = f"YT medido a {y['age']:.1f} h: vistas {y.get('views',0):.0f}"; yt_views.append(y.get("views", 0))
            else: yv = "YT sin medición en la franja"
            print(f"  {v} {cal[v]['categoria'][:5]:5} franja {cal[v]['slot']} | {tt} | {yv}")
        med = lambda x: f"{statistics.median(x):.2f}" if x else "—"
        print(f"  mediana (n TT={len(tt_views)}, n YT={len(yt_views)}): TT vistas {med(tt_views)}, visionado medio {med(tt_watch)} s, "
              f"prop. media vista {statistics.median(tt_prop):.0%}" if tt_prop else f"  sin datos en esta franja (n=0)", end="")
        print(f", YT vistas {med(yt_views)}" if tt_prop else "")

def cmd_compare_arms(args):
    """compare-arms [72h|24h] -> season-2 hook experiment: arm A (definitional question) vs arm B (situated question),
    per-video exact ages and medians. TikTok 'prop. media vista' = average watch time / duration (NOT completion).
    YouTube 'stayed to watch' and 'average percentage viewed' are NOT in Buffer: they need the YouTube Studio export."""
    import statistics
    band = args[0] if args else "72h"; lo, hi = BANDS[band]; centre = 72 if band == "72h" else 24
    ed = load(f"{REPO}/pipeline/editorial.json", {}) or {}; arms = (ed.get("experiment") or {}).get("arms") or {}
    sent = load(SENT_AT, {}) or {}; st = state(); best = {}
    if os.path.exists(f"{REPO}/logs/metrics.csv"):
        rows = {}
        for r in csv.DictReader(open(f"{REPO}/logs/metrics.csv")):
            if r["post_id"] not in sent or r["video_id"] not in arms: continue
            a = (dt.datetime.fromisoformat(r["captured_local"]) - dt.datetime.fromisoformat(sent[r["post_id"]].replace("Z", "+00:00"))).total_seconds() / 3600
            if lo <= a <= hi: rows.setdefault((r["video_id"], r["platform"], r["captured_local"]), {"age": a})[r["metric"]] = float(r["value"])
        for (v, p, c), m in rows.items():
            if (v, p) not in best or abs(m["age"] - centre) < abs(best[(v, p)]["age"] - centre): best[(v, p)] = m
    out = {"band": band, "arms": {}, "missing": "YouTube: decidió ver y porcentaje medio visto requieren export de YouTube Studio"}
    for arm in ("A", "B"):
        ids = sorted(v for v, a in arms.items() if a == arm); prop, ytv = [], []
        for v in ids:
            t, y = best.get((v, "tiktok")), best.get((v, "youtube")); d = (st["videos"].get(v, {}).get("qa") or {}).get("duration_s")
            if t and d: prop.append(t.get("averageTimeWatched", 0) / d)
            if y: ytv.append(y.get("views", 0))
        out["arms"][arm] = {"ids": ids, "n_tt": len(prop), "n_yt": len(ytv),
                            "tt_prop_media_vista_mediana": round(statistics.median(prop), 3) if prop else None,
                            "yt_vistas_mediana": statistics.median(ytv) if ytv else None}
    a, b = out["arms"]["A"], out["arms"]["B"]
    ready = a["n_tt"] >= 10 and b["n_tt"] >= 10
    out["decision"] = (None if not ready else
        ("B" if (b["tt_prop_media_vista_mediana"] - a["tt_prop_media_vista_mediana"] >= 0.02 and
                 (a["yt_vistas_mediana"] is None or b["yt_vistas_mediana"] is None or b["yt_vistas_mediana"] >= 0.9 * a["yt_vistas_mediana"]))
         else "sin diferencia"))
    print(json.dumps(out, ensure_ascii=False, indent=1))

LOCK_TTL = dt.timedelta(hours=2)

def cmd_lock(args):
    """lock acquire|check|release — one run at a time. The lock lives in the repo (pipeline/lock.json) so a second
    session sees it after cloning. acquire writes a random token, kept by this clone in .git/curiolab_lock_token
    (never committed). check/release only act if the remote lock carries THIS clone's token, so a run never frees a
    lock that another run took over. A lock older than LOCK_TTL is stale and may be taken over (logged as WARN).
    release requires a clean worktree (commit the run first) and fails loudly if pull/commit/push fail; in that case
    the remote lock stays and expires after LOCK_TTL."""
    import secrets
    action = args[0]; p = f"{REPO}/pipeline/lock.json"; tokfile = f"{REPO}/.git/curiolab_lock_token"
    git = lambda *a: subprocess.run(["git", "-C", REPO, *a], capture_output=True, text=True)
    mine = open(tokfile).read().strip() if os.path.exists(tokfile) else None
    f = git("fetch", "-q", "origin", "main")   # read the REMOTE lock without touching the worktree
    if f.returncode != 0:
        print(f"ERROR: git fetch falló: {f.stderr.strip()[:300]}"); sys.exit(8 if action == "release" else 4)
    shown = git("show", "origin/main:pipeline/lock.json")
    cur = json.loads(shown.stdout) if shown.returncode == 0 and shown.stdout.strip() else None
    owner = bool(cur and mine and cur.get("token") == mine)
    if action == "check":
        print("OWNER" if owner else ("NOT_OWNER" if cur else "NONE")); sys.exit(0 if owner else 7)
    if action == "release":
        if not cur: print("OK (sin candado)"); return
        if not owner:
            print(f"NOT_OWNER: el candado ({cur['since']}) es de otra ejecución; no se toca"); log("WARN", "release: candado ajeno, no se libera"); sys.exit(7)
        dirty = [l for l in git("status", "--porcelain").stdout.splitlines() if not l.endswith("pipeline/lock.json")]
        if dirty:
            print(f"ERROR: cambios sin commit ({len(dirty)}); haz commit y push de la ejecución antes de liberar"); sys.exit(8)
    if action == "acquire" and cur and now_local() - dt.datetime.fromisoformat(cur["since"]) < LOCK_TTL:
        print(f"BUSY since {cur['since']}"); log("WARN", f"run skipped: lock held since {cur['since']}"); sys.exit(4)
    r = git("pull", "-q", "--rebase", "origin", "main")
    if r.returncode != 0:
        print(f"ERROR: git pull falló: {r.stderr.strip()[:300]}"); sys.exit(8 if action == "release" else 4)
    if action == "acquire":
        if cur: log("WARN", f"lock caducado desde {cur['since']} retomado")
        tok = secrets.token_hex(8); save(p, {"since": now_local().isoformat(timespec="seconds"), "token": tok})
        open(tokfile, "w").write(tok)
        save(RUN_STATUS, {"run_id": tok[:6], "started": now_local().isoformat(timespec="seconds"), "stages": {}})
    else:   # release (ownership checked above against the remote lock)
        if os.path.exists(p): os.remove(p)
    git("add", "-A", "pipeline/lock.json")
    if action == "acquire" and os.path.exists(f"{REPO}/logs/run_log.csv"): git("add", "logs/run_log.csv")   # keeps a takeover WARN
    if action == "acquire": git("add", "pipeline/run_status.json")   # fresh stage journal for this run
    c = git("-c", "user.name=CurioLab bot", "-c", "user.email=noreply@anthropic.com", "commit", "-qm", f"lock {action}")
    if c.returncode != 0:
        print(f"ERROR: commit del candado falló: {(c.stderr or c.stdout).strip()[:300]}"); sys.exit(8 if action == "release" else 4)
    r = git("push", "-q", "origin", "main")
    if r.returncode != 0 and action == "release":   # someone pushed meanwhile: rebase once and retry
        if git("pull", "-q", "--rebase", "origin", "main").returncode == 0: r = git("push", "-q", "origin", "main")
    if r.returncode != 0:
        if action == "acquire":
            git("reset", "-q", "HEAD~1")   # undo only our lock commit; nothing else is touched
            if git("cat-file", "-e", "HEAD:pipeline/lock.json").returncode == 0: git("checkout", "-q", "HEAD", "--", "pipeline/lock.json")
            elif os.path.exists(p): os.remove(p)
            if os.path.exists(tokfile): os.remove(tokfile)
            print("BUSY (push rejected)"); sys.exit(4)
        print(f"ERROR: push de la liberación falló: {r.stderr.strip()[:300]}; el candado caducará en {LOCK_TTL}"); sys.exit(8)
    if action == "release" and os.path.exists(tokfile): os.remove(tokfile)
    print("OK")

WEEKLY = (load(CONFIG_PATH, {}) or {}).get("weekly_metrics") or {}
YT_FIELDS = (("subscribersGained", "suscriptores ganados"), ("averageViewPercentage", "porcentaje medio visto"),
             ("stayedToWatchPct", "porcentaje que decidió ver"))

def week_bounds(monday=None):
    """Monday 00:00 .. next Monday 00:00 (America/New_York). Default: the last COMPLETE week."""
    if monday:
        d = dt.date.fromisoformat(monday)
    else:
        today = now_local().date(); d = today - dt.timedelta(days=today.weekday() + 7)
    assert d.weekday() == 0, f"{d} no es lunes"
    a = dt.datetime.combine(d, dt.time(0, 0), TZ); return a, a + dt.timedelta(days=7)

def cmd_weekly(args):
    """weekly [MONDAY] [--check] -> weekly YouTube/TikTok report for the season-2 videos.
    Views (both platforms) come from Buffer captures in logs/metrics.csv: per post, last cumulative value captured by the
    end of the week minus the last one before it starts. TikTok 'proporción media vista' is reported as TikTok only.
    YouTube subscribers gained, average % viewed and % that decided to watch (stayed-to-watch) are read ONLY from
    metrics/youtube_studio/<monday>.json (YouTube Studio / Analytics via vidIQ, or a Studio export); never estimated.
    Without that file each one is FALTANTE with the reason. Writes logs/weekly/<monday>.md and logs/weekly_metrics.csv.
    --check: prints DUE <monday> if the last complete week has no report yet, else DONE <monday> (writes nothing)."""
    check = "--check" in args; args = [a for a in args if a != "--check"]
    a, b = week_bounds(args[0] if args else None); monday = a.date().isoformat()
    out_md = f"{REPO}/logs/weekly/{monday}.md"
    if check:
        first = dt.date.fromisoformat(WEEKLY.get("first_week", START.isoformat()))
        print(("DONE " if os.path.exists(out_md) or a.date() < first else "DUE ") + monday); return
    st = state(); rows = []
    p = f"{REPO}/logs/metrics.csv"
    if os.path.exists(p):
        rows = [r for r in csv.DictReader(open(p, encoding="utf-8")) if in_season(r["video_id"])]
    last = {}   # (vid, plat, post, metric) -> [(ts, value)]
    for r in rows:
        ts = dt.datetime.fromisoformat(r["captured_local"]); k = (r["video_id"], r["platform"], r["post_id"], r["metric"])
        try: last.setdefault(k, []).append((ts, float(r["value"])))
        except ValueError: pass
    def val_at(series, t):
        xs = [v for ts, v in sorted(series) if ts < t]; return xs[-1] if xs else None
    views = {pl: 0.0 for pl in CHANNELS}; per_video = {}
    for (vid, pl, post, m), s in last.items():
        if m != "views": continue
        end, start = val_at(s, b), val_at(s, a)
        if end is None: continue
        views[pl] += end - (start or 0)
        per_video.setdefault(vid, {})[pl] = end
    prop = []   # TikTok proportion watched = averageTimeWatched / duration (latest capture in week)
    for (vid, pl, post, m), s in last.items():
        if pl != "tiktok" or m != "averageTimeWatched": continue
        v = val_at(s, b); dur = ((st["videos"].get(vid) or {}).get("qa") or {}).get("duration_s")
        if v is not None and dur: prop.append(v / dur)   # seconds / seconds, same as compare-arms
    prop.sort(); med = prop[len(prop) // 2] if prop else None
    studio_path = f"{REPO}/{WEEKLY.get('studio_dir', 'metrics/youtube_studio')}/{monday}.json"
    studio = load(studio_path)
    yt = {}
    for key, label in YT_FIELDS:
        v = ((studio or {}).get("channel") or {}).get(key) if studio else None
        if v is None:
            why = ("sin export de YouTube Studio para esta semana" if not studio else f"el export no trae '{key}'")
            yt[label] = {"value": None, "status": "FALTANTE", "reason": f"{why} ({os.path.relpath(studio_path, REPO)}); Buffer no da esta métrica"}
        else:
            yt[label] = {"value": v, "status": "OK", "source": studio.get("source", "YouTube Studio")}
    pub = sorted(k for k, v in st["videos"].items() if in_season(k) and any(
        (x.get("status") == "sent") for x in v["posts"].values()))
    res = {"week": monday, "from": a.isoformat(), "to": b.isoformat(), "published_videos_total": len(pub),
           "youtube": {"vistas (Buffer)": round(views["youtube"]), **yt},
           "tiktok": {"vistas (Buffer)": round(views["tiktok"]),
                      "proporción media vista, mediana (solo TikTok; NO sustituye a YouTube)": round(med, 3) if med is not None else None,
                      "n_videos_proporcion": len(prop)},
           "per_video_views_latest": per_video}
    if STUDIO.get("enabled") and b.date() > dt.date.fromisoformat(STUDIO["start_date"]):
        res["youtube"]["cobertura"] = "PARCIAL: Buffer no recibe métricas de publicaciones nativas"
        sv = ((studio or {}).get("channel") or {}).get("views")
        res["youtube"]["vistas (YouTube Studio)"] = {"value": sv, "status": "OK" if sv is not None else "FALTANTE",
                                                   "source": (studio or {}).get("source", "YouTube Studio")}
    os.makedirs(os.path.dirname(out_md), exist_ok=True)
    L = [f"# CurioLab — seguimiento semanal {monday} → {(b - dt.timedelta(days=1)).date().isoformat()} (America/New_York)", "",
         "| Plataforma | Métrica | Valor | Estado / fuente |", "|---|---|---|---|",
         f"| YouTube | vistas en la semana | {res['youtube']['vistas (Buffer)']} | Buffer (capturas de metrics.csv) |"]
    if "cobertura" in res["youtube"]:
        L[-1] += " Cobertura parcial desde la migración."
        x = res["youtube"]["vistas (YouTube Studio)"]
        L.append(f"| YouTube | vistas totales de la semana | {x['value'] if x['value'] is not None else '—'} | {x['status']}: {x['source']} |")
    for label in (l for _, l in YT_FIELDS):
        x = yt[label]; L.append(f"| YouTube | {label} | {x['value'] if x['value'] is not None else '—'} | "
                                + (x['status'] + ': ' + x['reason'] if x['status'] == 'FALTANTE' else 'OK: ' + x['source']) + " |")
    L += [f"| TikTok | vistas en la semana | {res['tiktok']['vistas (Buffer)']} | Buffer |",
          f"| TikTok | proporción media vista (mediana, n={len(prop)}) | {'—' if med is None else f'{med:.0%}'} | Buffer; solo TikTok (no sustituye a YouTube) |", "",
          "## Uso para mejoras", "Las propuestas (guion, tema, primeros segundos) se escriben debajo con su ficha: dato que la respalda o",
          "HIPÓTESIS + métrica, un cambio a la vez y sin interferir con el experimento vigente (`pipeline/editorial.json`).", ""]
    open(out_md, "w").write("\n".join(L) + "\n")
    wp = f"{REPO}/logs/weekly_metrics.csv"; new = not os.path.exists(wp)
    with open(wp, "a", newline="") as fh:
        w = csv.writer(fh)
        if new: w.writerow(["week", "platform", "metric", "value", "status", "source"])
        w.writerow([monday, "youtube", "vistas", res["youtube"]["vistas (Buffer)"], "PARCIAL" if "cobertura" in res["youtube"] else "OK", "Buffer"])
        if "cobertura" in res["youtube"]:
            x = res["youtube"]["vistas (YouTube Studio)"]
            w.writerow([monday, "youtube", "vistas_totales_studio", x["value"] if x["value"] is not None else "", x["status"], x["source"]])
        for label in (l for _, l in YT_FIELDS):
            x = yt[label]; w.writerow([monday, "youtube", label, x["value"] if x["value"] is not None else "", x["status"], x.get("source") or x.get("reason")])
        w.writerow([monday, "tiktok", "vistas", res["tiktok"]["vistas (Buffer)"], "OK", "Buffer"])
        w.writerow([monday, "tiktok", "proporcion_media_vista_mediana", "" if med is None else round(med, 3), "OK" if med is not None else "SIN DATOS", "Buffer"])
    print(json.dumps(res, ensure_ascii=False, indent=1))

def cmd_log(args):
    log(args[0], " ".join(args[1:]))

def cmd_export(_):
    cal = load(CAL); st = state()
    for r in cal:
        v = st["videos"][r["id"]]; r["estado"] = v["estado"]
        r["youtube_url"] = v["posts"].get("youtube", {}).get("url", "")
        r["tiktok_url"] = v["posts"].get("tiktok", {}).get("url", "")
        r["buffer_post_ids"] = "; ".join(f"{p}:{x['post_id']}" for p, x in v["posts"].items() if x.get("source") != "youtube_studio")
        r["youtube_studio_id"] = v["posts"].get("youtube", {}).get("post_id", "") if v["posts"].get("youtube", {}).get("source") == "youtube_studio" else ""
        r["archivo"] = v.get("media_url") or ""
        if v["estado"] == "PUBLISHED": r["notas"] = ""
    with open(f"{REPO}/calendar/CurioLab_calendario_90.csv", "w", newline="", encoding="utf-8-sig") as fh:
        fields = list(dict.fromkeys(k for r in cal for k in r))   # season-2 rows carry extra ficha fields
        w = csv.DictWriter(fh, fieldnames=fields, restval=""); w.writeheader(); w.writerows(cal)
    t2 = [r for r in cal if r.get("temporada") == 2]
    for r in t2:   # per-platform publish time (America/New_York): TikTok 3/day on the calendar slot, YouTube 2/day sequence
        for plat, col in (("tiktok", "tiktok_publica_NY"), ("youtube", "youtube_publica_NY")):
            rec = st["videos"][r["id"]]["posts"].get(plat, {})
            if plat == "youtube" and rec.get("source") == "youtube_studio":
                actual = rec.get("published_at") or rec.get("dueAt")
                r[col] = dt.datetime.fromisoformat(rec["published_at"]).astimezone(TZ).strftime("%Y-%m-%d %H:%M") if rec.get("published_at") else rec.get("published_date") or (dt.datetime.fromisoformat(actual).astimezone(TZ).strftime("%Y-%m-%d %H:%M") if actual else "")
            else:
                r[col] = platform_due(r["id"], plat).strftime("%Y-%m-%d %H:%M")
    if t2:
        with open(f"{REPO}/calendar/CurioLab_T2_calendario_270.csv", "w", newline="", encoding="utf-8-sig") as fh:
            w = csv.DictWriter(fh, fieldnames=list(t2[0].keys()), restval=""); w.writeheader(); w.writerows(t2)
    counts = {}
    for r in cal: counts[r["estado"]] = counts.get(r["estado"], 0) + 1
    L = ["# CurioLab Studio 30 — Manifiesto maestro", "", f"Actualizado: {now_local().isoformat(timespec='minutes')} (America/New_York) · Costo real: US$0", "",
         "## Estado", ""] + [f"- **{k}**: {v}" for k, v in sorted(counts.items())]
    se = season_end()
    L += ["", "## Cierre de la temporada 2 por plataforma (America/New_York)", "",
          f"- Producción: hasta {se['production_end']} (calendario 091–360)",
          f"- TikTok (3/día): {se['tiktok']['first'][:16]} → {se['tiktok']['last'][:16]} ({se['tiktok']['videos']} vídeos)",
          f"- YouTube (2/día, extensión 2026-12-01): {se['youtube']['first'][:16]} → {se['youtube']['last'][:16]} ({se['youtube']['videos']} vídeos)"]
    if STUDIO.get("enabled"):
        L.append(f"- YouTube Studio nativo: objetivo proyectado {se['youtube']['studio_target_last'][:16]}, sujeto a confirmación real (2/día).")
    L += ["", "## Vídeos con actividad", "", "| ID | Fecha | Título | Estado | YouTube | TikTok | QA |", "|---|---|---|---|---|---|---|"]
    for r in cal:
        v = st["videos"][r["id"]]
        if r["estado"] == "PLANNED" and not v["posts"]: continue
        qa = v["qa"]; qas = f"{'PASS' if qa['all_pass'] else 'FAIL'} {qa['duration_s']} s {qa['lufs']} LUFS" if qa else "verificado (fase anterior)"
        L.append(f"| {r['id']} | {r['fecha']} | {r['titulo']} | {r['estado']} | {r['youtube_url'] or '—'} | {r['tiktok_url'] or '—'} | {qas} |")
    L += ["", "## Calendario completo", ""]
    for r in cal:
        L.append(f"- {r['id']} · {r['fecha']} · {r['categoria']} · {r['titulo']} · {r['estado']}")
    open(f"{REPO}/manifest/CurioLab_manifiesto.md", "w").write("\n".join(L) + "\n")
    save(f"{REPO}/manifest/CurioLab_manifiesto.json", {"actualizado": now_local().isoformat(timespec="minutes"), "estados": counts,
         "costo_real_usd": 0, "videos": {r["id"]: {**{k: r[k] for k in ("fecha", "titulo", "categoria", "estado")}, **st["videos"][r["id"]]} for r in cal}})
    print(counts)

if __name__ == "__main__":
    if TRANSITION.get("enabled") and sys.argv[1] in ("render", "host", "record", "create-next"):
        print("REFUSED: transición 3D; no crear, renderizar, alojar o registrar nuevos posts del catálogo anterior"); sys.exit(5)
    {"guard": cmd_guard, "status": cmd_status, "render": cmd_render, "host": cmd_host, "caption": cmd_caption,
     "studio-record": lambda a: __import__("studio_direct").cmd_record(a),
     "studio-plan": lambda a: __import__("studio_direct").cmd_plan(a),
     "record": cmd_record, "lock": cmd_lock, "season-end": cmd_season_end, "weekly": cmd_weekly, "metrics-due": cmd_metrics_due, "compare": cmd_compare, "compare-arms": cmd_compare_arms, "metrics": cmd_metrics, "log": cmd_log, "export": cmd_export, "stage": cmd_stage, "yt-dryrun": cmd_yt_dryrun,
     **{k: (lambda a, k=k: getattr(__import__("queue_editorial"), "cmd_" + k.replace("-", "_"))(a))
        for k in ("snapshot-query", "snapshot-links", "queue", "create-next", "editorial", "cycle")}}[sys.argv[1]](sys.argv[2:])
