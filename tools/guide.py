"""The face shape guide itself: plain functions over data.json, with no network and no Dify code."""

import json
from pathlib import Path
from typing import Any

DATA = json.loads((Path(__file__).parent / "data.json").read_text(encoding="utf-8"))
SHAPES = {s["id"]: s for s in DATA["shapes"]}
AGES = ("20-29", "30-39", "40-49", "50-59")


def find(length: str, widest: str, jaw: str) -> dict[str, Any]:
    shape = DATA["paths"].get(f"{length}-{widest}-{jaw}")
    if shape is None:
        raise ValueError("Use one of the listed answers for length, widest and jaw.")
    return ideas(shape)


def ideas(shape: str, cuts_for: str = "both") -> dict[str, Any]:
    s = _shape(shape)
    if cuts_for not in ("both", "women", "men"):
        raise ValueError("cuts_for must be both, women or men.")
    sexes = ("women", "men") if cuts_for == "both" else (cuts_for,)
    return {
        "shape": s["id"], "name": s["name"], "looks": s["looks"], "hair": {x: s["hair"][x] for x in sexes}, "glasses": s["glasses"],
        "haircuts": {x: [{"name": c["name"], "what": c["what"]} for c in s["cuts"][x]] for x in sexes},
        "note": DATA["note"], "more": s["page"],
    }


def shares(age: str = "all") -> dict[str, Any]:
    if age != "all" and age not in AGES:
        raise ValueError("age must be all, 20-29, 30-39, 40-49 or 50-59.")
    def row(sex: str) -> dict[str, int]:
        return {k: s[f"{sex}Per100"] if age == "all" else s[f"{sex}ByAge"][age] for k, s in SHAPES.items()}
    return {"age": "20-59" if age == "all" else age, "women_per_100": row("women"), "men_per_100": row("men"), "source": DATA["source"]}


def _shape(shape: str) -> dict[str, Any]:
    if shape not in SHAPES:
        raise ValueError("shape must be oval, long, round, square, heart or diamond.")
    return SHAPES[shape]
