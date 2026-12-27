"""Audit fitted meshes, print projects, assembly books and individual downloads."""
import argparse
import base64
import csv
import json
import math
from pathlib import Path
import re
from xml.etree import ElementTree as ET
from zipfile import ZipFile

import fitz
import numpy as np
from PIL import Image
import trimesh

from working_populate import ROOT, PART_ID, read_yaml
from working_printed_pieces import links, digest
from working_scad import get_jt500_print_offsets


def metadata(node):
    return {m.get("key"):m.get("value") for m in node.findall("metadata") if m.get("key")}


def projects(folder,items,required):
    index = read_yaml(folder/"plates.yaml")
    assert index["template_sha256"]==digest(ROOT/index["template"])
    assert len(items)==index["total_plates"]
    assert len(index["files"])==math.ceil(len(items)/9)
    reports = {r["file"]:r for r in index.get("slice_validation",[])}
    count = 0
    for vol in index["files"]:
        path = folder/vol["file"]
        assert digest(path)==vol["sha256"]
        with ZipFile(path) as archive:
            model = archive.read("3D/3dmodel.model")
            settings = ET.fromstring(archive.read("Metadata/model_settings.config"))
            printer = json.loads(archive.read("Metadata/project_settings.config"))
        assert printer["filament_type"][0]=="PLA" and float(printer["layer_height"])==.2
        bodies = re.findall(rb"<mesh>(.*?)</mesh>",model,re.S)
        objects = {x.get("id"):metadata(x) for x in settings.findall("object")}
        build = ET.fromstring(model[model.index(b"<build>"):model.index(b"</build>")+8])
        length = len(vol["plates"])
        assert sum(r['printed_pieces'] for r in vol['plates'])==len(bodies)==len(objects)==len(build)
        if required or reports:
            report = reports[path.name]
            assert report["sha256"]==vol["sha256"] and len(report["plates"])==length
        cols = math.ceil(math.sqrt(length))
        for n,(row,plate) in enumerate(zip(vol["plates"],settings.findall("plate"),strict=True)):
            base,p = items[count]
            count += 1
            assert row["part_id"]==base.name and row["plate"]==n+1==int(metadata(plate)["plater_id"])
            assert metadata(plate)["plater_name"]==p["name_proper"]==row["name"]
            assert row["printed_pieces"]==len(p["oobb_details"]["printed_pieces"])
            offsets = get_jt500_print_offsets(**p["oobb_details"])
            translation = []
            bounds = []
            for j,(obj,spec) in enumerate(zip(plate.findall("model_instance"),p["oobb_details"]["printed_pieces"],strict=True)):
                k = sum(r["printed_pieces"] for r in vol["plates"][:n])+j
                oid = metadata(obj)["object_id"]
                assert oid==build[k].get("objectid") and objects[oid]["name"]==spec["name"]
                assert objects[oid]["extruder"]=="1" and build[k].get("printable")=="1"
                file = base/(spec["source"]+".stl")
                assert row["source_stls"][j]==file.relative_to(ROOT).as_posix()
                assert row["source_sha256"][j]==digest(file)
                mesh = trimesh.load_mesh(file)
                vertices = np.array(re.findall(rb'<vertex x="([^"]+)" y="([^"]+)" z="([^"]+)"',bodies[k]),dtype=float)
                faces = np.array(re.findall(rb'<triangle v1="(\d+)" v2="(\d+)" v3="(\d+)"',bodies[k]),dtype=int)
                assert np.allclose(vertices,mesh.vertices-mesh.bounds[0],rtol=0,atol=.00001),file
                assert np.array_equal(faces,mesh.faces)
                tr = list(map(float,build[k].get("transform").split()))
                assert tr[:9]==[1,0,0,0,1,0,0,0,1] and tr[11]==0
                low = np.array(tr[9:11])-256*1.2*np.array([n%cols,-(n//cols)])
                high = low+mesh.extents[:2]
                assert min(low)>=2.999 and max(high)<=253.001 and (low[0]>=18 or low[1]>=28)
                translation.append(low - mesh.bounds[0,:2] - offsets[spec["role"]][:2])
                bounds.append((low,high))
            assert np.allclose(translation, translation[0], rtol=0, atol=.001)
            from itertools import combinations
            for (a,b),(c,d) in combinations(bounds,2):
                assert np.any(b<=c) or np.any(d<=a)
            if required or reports:
                result = report["plates"][n]
                assert result["plate"]==n+1 and result["objects"]==len(bounds) and result["filament_slots"]==[1]
                assert not result["warnings"] and result["gcode_bytes"]>0
    assert count==len(items)
    return len(index["files"])


def book(folder,p):
    out = folder/"assembly"
    data = json.loads((out/"assembly_manifest.json").read_bytes())
    report = json.loads((out/"validation.json").read_bytes())
    for file,sha in data["source_hashes"].items():
        assert digest(ROOT/file)==sha, file
    assert data["printed_piece_count"]==3
    assert data["physical_item_count"] == 22
    steps = p["documentation"]["steps"]
    assert [s["action"] for s in steps]==[s["action"] for s in data["steps"]]
    assert len(data["steps"][-1]["cumulative_instances"]) == data["physical_item_count"]
    with (out/"parts.csv").open(encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    assert len(rows)==len(data["parts"])
    for r in rows:
        item = data["parts"][r["key"]]
        assert int(r["quantity"])==item["quantity"] and int(r["step"])==item["step"]
        assert r["id"]==item["id"] and r["short_url"]==item.get("short_url","")
    pdf = out/"assembly_instructions.pdf"
    html = out/"assembly_instructions.html"
    assert digest(pdf)==report["pdf_sha256"] and digest(html)==report["html_sha256"]
    viewer = json.loads(html.read_text(encoding="utf-8").split('<script id="viewer-data" type="application/json">')[1].split('</script>')[0])
    assert [x["steps"] for x in viewer["slides"] if x["kind"]=="instructions"]==[[1,2,3,4],[5,6]]
    assert len(viewer["slides"])==len(viewer["images"])==8
    assert {x["name"]:base64.b64decode(x["base64"]) for x in viewer["downloads"]}=={pdf.name:pdf.read_bytes(),"parts.csv":(out/"parts.csv").read_bytes()}
    with fitz.open(pdf) as document:
        assert len(document)==8
        assert folder.name in "".join(document[0].get_text().split()),folder.name
        for i,page in enumerate(document,1):
            assert abs(page.rect.width-842)<1 and abs(page.rect.height-595)<1
            with Image.open(out/f"pages/page_{i:02d}.png") as im:
                im.verify()
        expected = {item["identity_source"] for item in data["parts"].values()}
        assert len(expected) == 7
        assert {link["uri"] for link in document[2].get_links()} == expected
        assert {link["uri"] for i in (3,4) for link in document[i].get_links()} == expected
    for i in range(1,len(steps)+2):
        assert (out/f"cards/step_{i:02d}.png").is_file()


def main(**kwargs):
    kwargs.setdefault("require_slice", False)
    folder = ROOT/"parts"/PART_ID
    part = read_yaml(folder/"working.yaml")
    specs = part["oobb_details"]["printed_pieces"]
    assert read_yaml(ROOT/"config/part_details"/PART_ID/"working.yaml") == part["oobb_details"]
    assert read_yaml(ROOT/"parts_source"/PART_ID/"working.yaml")["oobb_details"] == part["oobb_details"]
    assert part["id"] == PART_ID
    rows = json.loads((folder/"pieces.json").read_bytes())
    for row, spec in zip(rows, specs, strict=True):
        assert row["links"] == links(part, spec["index"])
        assert row["role"] == spec["role"] and row["step"] == spec["step"]
        leaf = folder/row["folder"]
        assert read_yaml(leaf/"piece.yaml") == row
        for name in ("3dpr.scad","3dpr.stl","3dpr.png"):
            assert digest(leaf/name) == row["sha256"][name]
    for location in (folder, ROOT/"output/main"):
        projects(location, [(folder, part)], kwargs["require_slice"])
    book(folder, part)
    from working_documentation import validate_links
    print(f"Checked three pieces, both P1S projects, PDF, offline downloads and {validate_links()} local links.")


if __name__ == "__main__":
    import sys
    main(require_slice="--slice" in sys.argv)
