"""Generate individual print sources and verify against the production layout."""
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory

import numpy as np
import trimesh
import yaml

from working_printed_pieces import describe, digest, write_exports
from working_populate import read_yaml


def equivalent(left, right):
    if not left.is_volume or not right.is_volume:
        return False
    if left.euler_number != right.euler_number or not np.allclose(left.bounds, right.bounds, atol=.0001):
        return False
    if abs(left.volume - right.volume) > .1 or abs(left.area - right.area) > .1:
        return False
    return all(abs(a.difference(b, engine="manifold").volume) < .05
               for a, b in ((left, right), (right, left)))


def compile_layout(folder, openscad):
    # Manifold may reorder triangles between builds. Keep equivalent published bytes.
    path = folder/"3dpr.stl"
    with TemporaryDirectory(dir=folder) as temp:
        export = Path(temp)/path.name
        compile_scad(folder/"3dpr.scad", export, openscad)
        fresh = trimesh.load_mesh(export)
        if not fresh.is_volume or fresh.body_count != 3:
            raise ValueError("Invalid JT-500 layout")
        if not path.exists() or not equivalent(fresh, trimesh.load_mesh(path)):
            export.replace(path)


def compile_scad(source, target, openscad):
    subprocess.run([openscad, "--backend=Manifold", "--export-format", "binstl",
                    "-o", str(target), str(source)], check=True)


def build(folder, d, openscad):
    import opsc
    import working_scad

    for spec in d["printed_pieces"]:
        role = spec["role"]
        target = folder/spec["source"]
        target.parent.mkdir(exist_ok=True)
        thing = dict(components=[], components_objects=[], components_string=[])
        working_scad.get_holder_motor_pump_submersible_jt_500(thing, **dict(d, piece=role))
        source = target.with_suffix(".scad")
        opsc.opsc_make_object(str(source), thing["components"], mode="3dpr")
        source.write_bytes(source.read_bytes().replace(b"\r\n", b"\n"))
        cached = folder/"render/mesh_cache"/(role+".stl")
        with TemporaryDirectory(dir=folder) as temp:
            test = Path(temp)/"single.stl"
            compile_scad(source, test, openscad)
            if not equivalent(trimesh.load_mesh(test), trimesh.load_mesh(cached)):
                raise ValueError(f"Standalone CAD differs from the print plate for {role}")
        shutil.copyfile(cached, target.with_suffix(".stl"))


def main(**kwargs):
    folder = Path(kwargs["folder"])
    part = read_yaml(folder/"working.yaml")
    rows = describe(folder, part["oobb_details"]["printed_pieces"])
    for row in rows:
        role = row["role"]
        leaf = folder/row["folder"]
        shutil.copyfile(folder/f"assembly/render/raw/part_{role}.png", leaf/"3dpr.png")
        row.update(quantity=1, usage=part["documentation"]["part_notes"][role],
                   sha256={name: digest(leaf/name) for name in ("3dpr.stl","3dpr.scad","3dpr.png")})
        (leaf/"piece.yaml").write_text(yaml.safe_dump(row, sort_keys=False, allow_unicode=True), encoding="utf-8")
    write_exports(folder, rows)
