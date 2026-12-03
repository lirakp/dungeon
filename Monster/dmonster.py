"""Velmora-Monster: Modell -> Texturen -> Knochengerüst -> Bewegungen, alles über Meshy."""
import json
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor
import run_houses as rh

WS = "/home/claude/meshy_output"
OUT = "/home/claude/Dungeon_Monster"
STATE = "/home/claude/houses/state_dmonster.json"
STYLE = ("dark fantasy creature, Elden Ring style, realistic, highly detailed, grim, weathered, "
         "full body, standing, game character, no base, no ground")

# Bewegungen aus Meshys Katalog (IDs geprüft): Kampf-Ruhe, Angriff, Treffer, Tod, Extras
ANIM = {
    "Idle": 89, "Angriff": 4, "Schwerthieb": 219, "Zauber": 129, "Treffer": 171, "Tod": 8,
    "Schrei": 386, "Schlurfen": 112, "Sprungangriff": 86, "Bodenschlag": 127,
}

MONSTER = []  # wird aus dungeon_monster_liste.py gesetzt


def run(args, timeout=900):
    return rh.run(args, timeout)


def task_id(r):
    return (r.get("result") or {}).get("task_id")


def warte(resource, tid, P, stage):
    r = run([resource, "wait", tid, "--timeout", "900", "--project", P, "--stage", stage, "--workspace", WS], timeout=1000)
    task = (r.get("result") or {}).get("task") or {}
    return task.get("status"), r


def submit(args, name, was):
    for attempt in range(6):
        r = run(args)
        tid = task_id(r)
        if tid:
            return tid
        rh.log(name, was, "Abgabe fehlgeschlagen, neuer Versuch", r.get("error"))
        time.sleep(30)
    return None


def baue(m, st):
    rang, name, prompt, tex, hoehe, anims, gerust = m
    s = st.setdefault(name, {"rang": rang})
    d = f"{OUT}/Rang_{rang}/{name}"
    os.makedirs(d, exist_ok=True)
    try:
        if not s.get("preview"):
            daten = {"should_remesh": True, "topology": "triangle", "target_polycount": (50000 if gerust else 35000) if rang in ("D", "C") else (60000 if rang == "B" else 70000 if rang == "A" else 90000)}
            args = ["text-to-3d", "create", "--mode", "preview", "--prompt", f"{prompt}, {STYLE}"[:600],
                    "--target-formats", "glb,fbx", "--data", json.dumps(daten), "--async"]
            if gerust:
                args[6:6] = ["--pose-mode", "a-pose"]
            s["preview"] = submit(args, name, "Modell"); rh.save_state(st)
        if not s.get("project"):
            r = run(["project", "init", "--root", WS, "--name", f"Monster_{name}", "--task-id", s["preview"],
                     "--task-type", "text-to-3d", "--workspace", WS])
            s["project"] = r["result"]["project_dir"]; rh.save_state(st)
        P = s["project"]
        if not s.get("preview_ok"):
            stt, r = warte("text-to-3d", s["preview"], P, "preview")
            rh.log(name, "Modell", stt)
            if stt != "SUCCEEDED":
                s["fehler"] = f"preview {stt}"; rh.save_state(st); return
            s["preview_ok"] = True; rh.save_state(st)
        if not s.get("refine"):
            s["refine"] = submit(["text-to-3d", "create", "--mode", "refine", "--preview-task-id", s["preview"],
                                  "--enable-pbr", "true", "--texture-resolution", "2k",
                                  "--texture-prompt", f"{tex}, realistic dark fantasy", "--target-formats", "glb,fbx",
                                  "--async", "--project", P, "--stage", "refine", "--workspace", WS], name, "Texturen")
            rh.save_state(st)
        if not s.get("refine_ok"):
            stt, r = warte("text-to-3d", s["refine"], P, "refine")
            rh.log(name, "Texturen", stt)
            if stt != "SUCCEEDED":
                s["fehler"] = f"refine {stt}"; rh.save_state(st); return
            s["refine_ok"] = True; rh.save_state(st)
            T = f"{P}/task_{s['refine']}.json"
            c = ["--project", P, "--stage", "delivered", "--workspace", "/home/claude", "--overwrite"]
            if not gerust:
                run(["download", "--task-json", T, "--model-format", "glb", "--output", f"{d}/SM_{name}.glb"] + c)
            run(["download", "--task-json", T, "--asset", "thumbnail.primary", "--output", f"{d}/Vorschau_{name}.png"] + c)
        if not gerust:
            s["fertig"] = True; rh.save_state(st); rh.log(name, "FERTIG (ohne Gerüst)"); return
        if not s.get("rig"):
            s["rig"] = submit(["rigging", "create", "--input-task-id", s["refine"], "--height-meters", str(hoehe),
                               "--async", "--project", P, "--stage", "rigging", "--workspace", WS], name, "Gerüst")
            rh.save_state(st)
        if not s.get("rig_ok"):
            stt, r = warte("rigging", s["rig"], P, "rigging")
            rh.log(name, "Gerüst", stt)
            if stt != "SUCCEEDED":
                s["fehler"] = f"rigging {stt} {(r.get('result') or {}).get('task', {}).get('task_error')}"; rh.save_state(st); return
            s["rig_ok"] = True; rh.save_state(st)
            T = f"{P}/task_{s['rig']}.json"
            c = ["--project", P, "--stage", "rigging", "--workspace", "/home/claude", "--overwrite"]
            run(["download", "--task-json", T, "--asset", "result.rigged_character_fbx_url", "--output", f"{d}/SK_{name}.fbx"] + c)
        s.setdefault("anim", {})
        for a in ["Gehen", "Rennen"] + list(anims):
            if a in s["anim"] and s["anim"][a].get("ok"):
                continue
            ai = s["anim"].setdefault(a, {})
            if not ai.get("id"):
                ai["id"] = submit(["animate", "create", "--rig-task-id", s["rig"], "--action-id", str(ANIM[a]),
                                   "--post-process-operation", "extract_armature", "--async", "--project", P, "--stage", f"anim_{a}", "--workspace", WS], name, a)
                rh.save_state(st)
            stt, r = warte("animate", ai["id"], P, f"anim_{a}")
            if stt == "SUCCEEDED":
                T = f"{P}/task_{ai['id']}.json"
                c = ["--project", P, "--stage", f"anim_{a}", "--workspace", "/home/claude", "--overwrite"]
                ok = False
                for key in ("result.processed_armature_fbx_url", "result.animation_fbx_url"):
                    rr = run(["download", "--task-json", T, "--asset", key, "--output", f"{d}/A_{name}_{a}.fbx"] + c)
                    if rr.get("ok"):
                        ok = True; break
                if not ok:
                    lst = run(["download", "--task-json", T, "--list"])
                    rh.log(name, a, "Download-Schlüssel unklar", json.dumps(lst)[:600])
                ai["ok"] = True
            else:
                ai["fehler"] = stt
            rh.save_state(st)
        s["fertig"] = all(s["anim"].get(a, {}).get("ok") for a in ["Gehen", "Rennen"] + list(anims))
        s.pop("fehler", None) if s["fertig"] else None
        rh.save_state(st)
        rh.log(name, "FERTIG" if s["fertig"] else "TEILWEISE")
    except Exception as e:
        s["fehler"] = repr(e); rh.save_state(st); rh.log(name, "EXCEPTION", e)


if __name__ == "__main__":
    import importlib
    MONSTER = importlib.import_module(os.environ.get("LISTE", "dungeon_monster_liste")).MONSTER
    import monster as _m
    ANIM.update(_m.ANIM)
    rh.STATE = STATE
    st = rh.load_state()
    nur = sys.argv[1].split(",") if len(sys.argv) > 1 else None
    todo = [m for m in MONSTER if (not nur or m[1] in nur) and not st.get(m[1], {}).get("fertig")]
    with ThreadPoolExecutor(max_workers=5) as ex:
        for m in todo:
            ex.submit(baue, m, st); time.sleep(4)
    rh.log("MONSTER DURCH", sum(1 for v in st.values() if v.get("fertig")), "fertig")
