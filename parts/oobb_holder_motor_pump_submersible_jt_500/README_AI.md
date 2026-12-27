# oobb_holder_motor_pump_submersible_jt_500 · reproduction

<!-- workshop:start -->
## Recreate this design

[Design](README.md) · [Edit inputs](../../config/part_details/oobb_holder_motor_pump_submersible_jt_500/working.yaml) · [Resolved record](working.yaml) · [Populated record](../../parts_source/oobb_holder_motor_pump_submersible_jt_500/working.yaml) · [Project workflow](../../README_AI.md)

Full ID `oobb_holder_motor_pump_submersible_jt_500`

Input | Value
---|---
`axial_clearance` | `0`
`base_foot_height` | `2.7`
`base_window_clearance` | `1`
`clamp_corner_radius` | `5`
`corner_clearance_diameter` | `15`
`depth` | `6`
`dimension_source` | `source_file/pump_dimension_reference.png`
`foot_pitch` | `60`
`foot_radius` | `4`
`foot_size` | `12`
`height` | `5`
`lid_depth` | `3`
`lid_nut_bottom` | `2`
`lid_screw_length` | `16`

Run from the repository root with Python 3.12 and OpenSCAD on PATH. The output goes to `build/recreate/` under this ID. This exports the committed geometry. Use the source workflow below after changing parameters.

```python
from pathlib import Path
import subprocess
import shutil

part = Path("parts") / "oobb_holder_motor_pump_submersible_jt_500"
output = Path("build") / "recreate" / part.name
output.mkdir(parents=True, exist_ok=True)
cad = shutil.which("openscad")
if not cad:
    raise FileNotFoundError("OpenSCAD")
files = ['3dpr.scad', 'part_1/3dpr.scad', 'part_2/3dpr.scad', 'part_3/3dpr.scad']
for name in files:
    dst = output / Path(name).with_suffix(".stl")
    dst.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([cad, "-o", str(dst), str(part / name)], check=True)
    assert dst.stat().st_size > 84, dst
```

To rebuild from the editable definition, run `python action_make_all.py --filter oobb_holder_motor_pump_submersible_jt_500` from the repository root. This updates published files and can also refresh shared indexes.

**Check the result** — Confirm the pump orientation and that the support ledges land between inlet slots. Check the 3 mm space below the fins. Check the 15.5 mm roof openings against the outlet and cable connector. Keep the inlet slots clear.

[Layout SCAD](3dpr.scad) · [Layout STL](3dpr.stl) · [Printer project](working.3mf) · [Plate assignments](plates.yaml) · [Assembly PDF](assembly/assembly_instructions.pdf) · [First of 3 indexed pieces](part_1/)
<!-- workshop:end -->
