"""Build editable P1S plates with the same 10 mm gaps as the combined STL."""
import sys
import trimesh

from working_populate import ROOT, PART_ID, read_yaml
from working_scad import get_jt500_print_offsets

sys.path.insert(0, str(ROOT/"components/print_profiles"))
from print_projects import publish_print_projects, slice_print_projects
from project_summary import SummaryPlate


def main(**kwargs):
    kwargs.setdefault("slice_profiles", False)
    folder = ROOT/"parts"/PART_ID
    part = read_yaml(folder/"working.yaml")
    d = part["oobb_details"]
    offsets = get_jt500_print_offsets(**d)
    pieces, paths, slots = [], [], []
    for spec in d["printed_pieces"]:
        source = folder/(spec["source"]+".stl")
        mesh = trimesh.load_mesh(source)
        if not mesh.is_volume or mesh.body_count != 1 or abs(mesh.bounds[0,2]) > .0001:
            raise ValueError(source)
        mesh.apply_translation(offsets[spec["role"]])
        pieces.append((spec["name"], mesh))
        paths.append(source.relative_to(ROOT).as_posix())
        slots.append(spec["slot"])
    doc = part["documentation"]
    plates = []
    plates.append(SummaryPlate(part_id=PART_ID, name=doc["title"], pieces=pieces,
                               source_stls=paths, filaments=slots, keep_layout=True,
                               notes="Base feet up, clamp on its open side and cover countersinks up. Check bridges."))
    indexes = publish_print_projects(plates=plates, template=ROOT/"source_file/print_profiles/default.3mf",
                                     repo_root=ROOT, title=doc["title"], description=doc["description"])
    if kwargs["slice_profiles"]:
        slice_print_projects(indexes)
    return indexes


if __name__ == "__main__":
    main(slice_profiles="--slice" in sys.argv)
