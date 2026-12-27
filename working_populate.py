"""Editable JT-500 geometry, inventory and assembly sequence."""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent
PART_ID = "oobb_holder_motor_pump_submersible_jt_500"
SOURCE = ROOT/"config/part_details"/PART_ID


def read_yaml(path):
    return yaml.safe_load(path.read_bytes())


def main(**kwargs):
    kwargs.setdefault("source", SOURCE)
    kwargs.setdefault("filter", "")
    source = Path(kwargs["source"])
    d = read_yaml(source/"working.yaml")
    doc = read_yaml(source/"assembly.yaml")
    identity = "_".join(d[key] for key in ("taxonomy_1","taxonomy_2","taxonomy_3") if d[key])
    if identity != PART_ID or source.name != identity or kwargs["filter"] not in identity:
        raise ValueError(f"No matching JT-500 source for {identity}")
    if d["piece"] != "all" or not d["prepare_print"] or not d["run_scad"]:
        raise ValueError("The holder needs a complete print layout")
    pieces = d["printed_pieces"]
    if [p["role"] for p in pieces] != ["base","top","lid"]:
        raise ValueError("Keep stable piece numbers for the base, clamp and cover")
    for i, piece in enumerate(pieces, 1):
        key = piece["role"]
        item = doc["parts"][key]
        if (piece["index"], piece["source"], piece["plate"], piece["quantity"]) != (i, f"part_{i}/3dpr", 1, 1):
            raise ValueError(piece)
        if (item["id"] != f"{identity}/part_{i}" or item["quantity"] != 1 or not item["printed"]
                or piece["name"] != item["name"] or key not in doc["steps"][piece["step"]-1]["add"]):
            raise ValueError(f"Assembly inventory mismatch for {key}")
    options = []
    options.append(dict(d, oobb_details=d, documentation=doc))
    return options


if __name__ == "__main__":
    main()
