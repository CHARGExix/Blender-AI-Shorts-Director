"""Validate an agent-written VO plan and print the asset request. Standard Python."""
import json
import math
import sys
from pathlib import Path


def require(test, message):
    if not test:
        raise ValueError(message)


def words(item, fields):
    for key in fields.split():
        require(isinstance(item.get(key), str) and item[key].strip(), "Missing text: "+key)


def validate(plan):
    words(plan, "title timing")
    require(plan["timing"] in ("verified", "estimated"), "Unknown timing status")
    duration = plan["duration"]
    require(math.isfinite(duration) and duration > 0, "Positive duration required")
    assets = {}
    for a in plan["assets"]:
        words(a, "id name kind source spec")
        require(a["id"] not in assets, "Duplicate asset ID")
        require(a["source"] in ("bring","build","present","optional"), "Unknown asset source")
        require(a["kind"] in ("model","motion","effect","set","audio"), "Unknown asset kind")
        if a["kind"] == "motion":
            words(a, "rig")
            require(a["seconds"] > 0 and math.isfinite(a["seconds"]), "Specify motion length")
        assets[a["id"]] = a
    for a in assets.values():
        if a["kind"] == "motion":
            require(assets.get(a["rig"],{}).get("kind") == "model", "Motion needs model ID")
    used = set()
    previous = 0
    for b in plan["beats"]:
        words(b, "cue action focus camera")
        require(b["start"] == previous and previous < b["end"] <= duration,
                "Cover the entire VO with contiguous beats including pauses")
        require(b["focus"] in b["uses"] and set(b["uses"]) <= assets.keys(),
                "Define each beat asset and include the focus")
        for k in b["uses"]:
            if assets[k]["kind"] == "motion":
                require(assets[k]["rig"] in b["uses"], "Include the actor with its motion")
        used.update(b["uses"])
        previous = b["end"]
    require(previous == duration, "Missing final beat")
    require(used == assets.keys(), "Unused assets: "+str(assets.keys()-used))
    return plan


def read(path):
    return validate(json.loads(Path(path).read_text(encoding="utf-8-sig")))


def brief(plan):
    validate(plan)
    lines = ["# "+plan["title"], "", f'Timing — {plan["timing"]}, {plan["duration"]} s']
    for src, title in [("bring","Bring these"),("present","Already available"),
                       ("build","Agent builds"),("optional","Optional")]:
        lines += ["", "## "+title]
        items = [a for a in plan["assets"] if a["source"] == src]
        if not items:
            lines.append("None.")
        for a in items:
            windows = ", ".join(f'{b["start"]}–{b["end"]}s' for b in plan["beats"]
                                if a["id"] in b["uses"])
            motion = f' for {a["rig"]}, {a["seconds"]}s' if a["kind"]=="motion" else ""
            lines.append(f'- **{a["name"]}** ({a["kind"]}{motion}, {windows}) — {a["spec"]}')
    lines += ["", "## Shot plan"]
    for b in plan["beats"]:
        lines.append(f'- {b["start"]}–{b["end"]}s · {b["cue"]} — {b["action"]} · {b["camera"]}')
    return "\n".join(lines)


if __name__ == "__main__":
    print(brief(read(sys.argv[1])))
