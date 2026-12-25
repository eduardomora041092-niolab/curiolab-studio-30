"""Owner-approved direct YouTube Studio route. No network, uploads or Buffer writes.
The operator must inspect Studio itself; a JSON assertion is not an API response.
"""
import datetime as dt
import hashlib
import json
import os
import re
import sys
from pathlib import Path
from collections import Counter

import daily as D

VIDEO_ID = re.compile(r"^[A-Za-z0-9_-]{11}$")
SOURCE = "youtube_studio"


def timestamp(x):
    if not isinstance(x, str):
        raise ValueError("timestamp ISO-8601 con zona requerido")
    v = dt.datetime.fromisoformat(x.replace("Z", "+00:00"))
    if v.utcoffset() is None:
        raise ValueError("timestamp ISO-8601 con zona requerido")
    return v


def local_date(p):
    if p.get("published_at"):
        return timestamp(p["published_at"]).astimezone(D.TZ).date()
    if p.get("published_date"):
        return dt.date.fromisoformat(p["published_date"])
    if p.get("dueAt"):
        return timestamp(p["dueAt"]).astimezone(D.TZ).date()
    return None


def pending(st, cal, now):
    """Non-executing proposal. Live Studio/Buffer reconciliation is still required before an upload."""
    cfg = D.STUDIO
    takens = Counter()
    occupied = set()
    for v in st["videos"].values():
        p = v["posts"].get("youtube", {})
        if p.get("status") not in ("scheduled", "sending", "sent"):
            continue
        day = local_date(p)
        if day:
            takens[day] += 1
        if p.get("dueAt"):
            occupied.add(timestamp(p["dueAt"]))
    slots = cfg["slots"]
    earliest = max(dt.date.fromisoformat(cfg["start_date"]), now.astimezone(D.TZ).date() + dt.timedelta(days=1))
    i = 0
    def next_slot():
        nonlocal i
        while True:
            day = earliest + dt.timedelta(days=i // len(slots))
            t = dt.datetime.combine(day, dt.time.fromisoformat(slots[i % len(slots)]), D.TZ)
            i += 1
            if day < earliest or takens[day] >= cfg["max_daily"] or t in occupied:
                continue
            takens[day] += 1
            occupied.add(t)
            return t
    result = []
    if D.TRANSITION.get("enabled"):
        return result  # legacy native queue archived; no uploads proposed
    for vid, r in sorted(cal.items()):
        if not (cfg["from_id"] <= vid <= D.LAST_ID):
            continue
        v = st["videos"][vid]
        p = v["posts"].get("youtube", {})
        if p.get("status") in ("scheduled", "sending", "sent"):
            continue
        if not v.get("media_url") or not (v.get("qa") or {}).get("all_pass"):
            break
        # Don't create a later unready video or before the season's original approved slot.
        t = next_slot()
        while t < D.platform_due(vid, "youtube"):
            # Do not reserve fictitious earlier slots; released slot is in the past relative to this candidate.
            takens[t.date()] -= 1
            occupied.discard(t)
            t = next_slot()
        result.append({"id": vid, "title": r["titulo"], "scheduled_at": t.isoformat(),
                       "media_url": v["media_url"], "channel_id": cfg["channel_id"]})
    return result


def apply_rows(rows, st, cal, now):
    """Validate the entire operator-observed batch before any state is written."""
    cfg = D.STUDIO
    if not cfg.get("enabled"):
        raise ValueError("ruta Studio no habilitada")
    if not isinstance(rows, list) or not rows:
        raise ValueError("se requiere una lista no vacía de observaciones de Studio")
    owner_by_id = {}
    for vid, v in st["videos"].items():
        p = v["posts"].get("youtube", {})
        if p.get("post_id") and (p.get("source") == SOURCE or VIDEO_ID.fullmatch(p["post_id"])):
            owner_by_id[p["post_id"]] = vid
    seen = set()
    remaining = []
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError("fila no válida")
        vid, pid = row.get("id"), row.get("youtube_id")
        if not isinstance(vid, str) or vid not in cal or vid in seen or not isinstance(pid, str) or not VIDEO_ID.fullmatch(pid):
            raise ValueError(f"IDs inválidos o repetidos: {vid}")
        seen.add(vid)
        if owner_by_id.get(pid, vid) != vid:
            raise ValueError(f"ID de YouTube {pid} pertenece a otro vídeo")
        owner_by_id[pid] = vid
        if row.get("source") != "YouTube Studio" or row.get("channel_id") != cfg["channel_id"]:
            raise ValueError(f"{vid}: fuente/canal incorrectos")
        if row.get("title") != cal[vid]["titulo"]:
            raise ValueError(f"{vid}: título observado no coincide con calendario")
        status = row.get("status")
        if status not in ("scheduled", "sent"):
            raise ValueError(f"{vid}: se requiere Programado o Público confirmado; no borradores")
        verified = timestamp(row.get("verified_at"))
        if verified > now + dt.timedelta(minutes=10):
            raise ValueError(f"{vid}: hora de observación futura")
        v = st["videos"][vid]
        old = v["posts"].get("youtube", {})
        if vid < cfg["from_id"] and (old.get("source"), old.get("post_id")) != (SOURCE, pid):
            raise ValueError(f"{vid}: fuera del intervalo autorizado; solo conciliación del mismo ID existente")
        if not v.get("media_url") or not (v.get("qa") or {}).get("all_pass"):
            raise ValueError(f"{vid}: falta archivo o QA")
        if old.get("status") in ("scheduled", "sending", "sent") and (old.get("source"), old.get("post_id")) != (SOURCE, pid):
            raise ValueError(f"{vid}: ya tiene otro post activo; no se sustituye")
        if old.get("source") == SOURCE and old.get("post_id") != pid:
            raise ValueError(f"{vid}: ID Studio distinto; investigar antes de cambiarlo")
        if old.get("status") == "sent" and status != "sent":
            raise ValueError(f"{vid}: no se degrada un Público confirmado")
        if old.get("verified_at") and verified < timestamp(old["verified_at"]):
            raise ValueError(f"{vid}: observación anterior a la registrada")
        new = {"post_id": pid, "source": SOURCE, "status": status,
               "url": f"https://www.youtube.com/shorts/{pid}",
               "recorded": verified.isoformat(), "verified_at": verified.isoformat(),
               "studio_channel_id": cfg["channel_id"]}
        if status == "scheduled":
            due = timestamp(row.get("scheduled_at"))
            if due <= verified:
                raise ValueError(f"{vid}: no se registra como programado un horario vencido al observar")
            if old.get("dueAt") and timestamp(old["dueAt"]) != due:
                raise ValueError(f"{vid}: horario existente cambió; requiere conciliación específica")
            if due < D.platform_due(vid, "youtube"):
                raise ValueError(f"{vid}: adelanta el calendario original")
            new["dueAt"] = due.isoformat()
        elif row.get("published_at"):
            pub = timestamp(row["published_at"])
            if pub > verified:
                raise ValueError(f"{vid}: publicación futura")
            new["published_at"] = pub.isoformat()
        elif row.get("published_date"):
            day = dt.date.fromisoformat(row["published_date"])
            if day > verified.astimezone(D.TZ).date():
                raise ValueError(f"{vid}: publicación futura")
            new["published_date"] = day.isoformat()
        elif old.get("published_at"):
            new["published_at"] = old["published_at"]
        elif old.get("published_date"):
            new["published_date"] = old["published_date"]
        if status == "sent" and vid >= cfg["from_id"] and not (new.get("published_at") or new.get("published_date")):
            raise ValueError(f"{vid}: falta fecha real publicada que muestra Studio")
        if old.get("dueAt") and status == "sent":
            new["dueAt"] = old["dueAt"]  # prior planned time is not actual publication time
        if old.get("status") == "error" and old.get("source") != SOURCE:
            new["previous_buffer_error"] = old
        elif old.get("previous_buffer_error"):
            new["previous_buffer_error"] = old["previous_buffer_error"]
        remaining.append((vid, v, new))
    # Validate the max two/day against all known live records in the migration period.
    prospective = {vid: v["posts"].get("youtube", {}) for vid, v in st["videos"].items()}
    prospective.update({vid: new for vid, _, new in remaining})
    counts = Counter()
    slots = set()
    for vid, p in prospective.items():
        if p.get("status") not in ("scheduled", "sending", "sent"):
            continue
        day = local_date(p)
        if day is None or day < dt.date.fromisoformat(cfg["start_date"]):
            continue
        counts[day] += 1
        if p.get("dueAt") and p.get("status") == "scheduled":
            slot = timestamp(p["dueAt"])
            if slot in slots:
                raise ValueError(f"{day}: horario ya ocupado")
            slots.add(slot)
    if any(n > cfg["max_daily"] for n in counts.values()):
        raise ValueError(f"límite {cfg['max_daily']}/día superado: {dict(counts)}")
    for vid, v, new in remaining:
        v["posts"]["youtube"] = new
        if all(v["posts"].get(p, {}).get("status") == "sent" for p in D.CHANNELS):
            v["estado"] = "PUBLISHED"
    return [vid for vid, _, _ in remaining]


def cmd_plan(_):
    if not D.STUDIO.get("enabled"):
        print("Studio no habilitado")
        sys.exit(5)
    st = D.state()
    cal = {r["id"]: r for r in D.load(D.CAL)}
    result = {"source": "propuesta local (NO es evidencia de Studio)", "max_daily": D.STUDIO["max_daily"],
              "required": "Antes de subir: verificar en Studio canal, título, horario y ausencia de duplicados; verificar también Buffer sin post vivo. No reintentar cargas inciertas.",
              "pending": pending(st, cal, D.now_local()),
              "unverified_scheduled": [{"id": vid, "post_id": p["post_id"], "dueAt": p.get("dueAt")}
                 for vid, v in sorted(st["videos"].items()) if (p := v["posts"].get("youtube", {})).get("source") == SOURCE
                 and p.get("status") == "scheduled" and p.get("dueAt") and timestamp(p["dueAt"]) <= D.now_local()]}
    print(json.dumps(result, ensure_ascii=False, indent=1))


def cmd_record(args):
    # This is a manual-observation import, NOT a Studio API or evidence acquisition tool.
    # The caller must keep the existing repository run lock / use a no-concurrent-write commit.
    if D.load(f"{D.REPO}/pipeline/lock.json"):
        # Explicitly refuse foreign lock. Local owner token is written only by daily.py lock acquire.
        tokp = Path(D.REPO) / ".git" / "curiolab_lock_token"
        lock = D.load(f"{D.REPO}/pipeline/lock.json")
        if not tokp.is_file() or tokp.read_text().strip() != lock.get("token"):
            print("REFUSED: candado de otra ejecución")
            sys.exit(5)
    try:
        raw = Path(args[0]).read_bytes()
        st = D.state()
        cal = {r["id"]: r for r in D.load(D.CAL)}
        ids = apply_rows(json.loads(raw), st, cal, D.now_local())
    except (OSError, ValueError, KeyError, TypeError) as e:
        print(f"REFUSED: {e}; no se escribe nada")
        sys.exit(5)
    # Archive operator report verbatim before changing state, under content hash.
    base = Path(D.REPO) / "evidence" / "youtube_studio"
    base.mkdir(parents=True, exist_ok=True)
    dest = base / ("observations-" + hashlib.sha256(raw).hexdigest() + ".json")
    if not dest.exists():
        t = dest.with_suffix(".tmp")
        t.write_bytes(raw)
        os.replace(t, dest)
    old_st = D.state()
    if st != old_st:
        D.save(D.STATE, st)
    print(json.dumps({"recorded": ids, "observation": str(dest.relative_to(D.REPO)),
                      "source": "declaración del operador tras inspección de YouTube Studio (no respuesta API)"}, ensure_ascii=False))
