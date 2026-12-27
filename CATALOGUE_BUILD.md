# Rebuilding the JT-500 holder

Run these commands at the repository root with the OOBB and OOMP Python environment active.

```powershell
python action_make_all.py --slice
python working_validate.py --slice
```

The first command regenerates the holder, tests it, slices both copies of the project in Bambu Studio, renders the studio views and assembly steps, builds the PDF and offline viewer, and checks them in headless Edge. The second audits the published files independently. Use Python 3.12 with assertions enabled. The build uses the project_base libraries including oobb, oomp, oomp_populate_helper, opsc and scad_help. Install the [Python dependencies](requirements-holder.txt) alongside them. The tested Windows setup includes OpenSCAD with Manifold support, Blender 5.2, Segoe UI fonts, Edge and Bambu Studio.

For a regular rebuild, `python action_make_all.py` skips slicing. The plate index retains slice results only while the 3MF checksum still matches. Use `--no-render` to reuse matching Blender scenes and images and `--no-browser` to omit Edge. A fresh build needs the renders. The older `action_make_holder.py` entry point uses the same pipeline. Native SolidCraft generation remains a separate optional [CAD workflow](CAD_BUILDING.md).

## Source and output

1. Edit [dimensions and print pieces](config/part_details/oobb_holder_motor_pump_submersible_jt_500/working.yaml) and [inventory and assembly](config/part_details/oobb_holder_motor_pump_submersible_jt_500/assembly.yaml). Dimensions use millimetres except grid width and height. Keep piece numbers stable. The base, clamp and cover are introduced at steps 1, 3 and 6.
2. `working_populate.py` validates the definitions. `working_oomp_populate.py` writes the full ID under `parts_source`. `working_oomp.py` creates the matching part and SVG label.
3. `working_verify.py` calls the SCAD generator and builds the original three-body STL and assembly view. `working_pieces.py` checks each standalone SCAD against its part of the layout by volume, surface area, bounds, topology and Boolean differences. The unit tests inspect both orientations, inlet openings, mounting holes and screw engagement.
4. `working_3mf.py` reuses the print offsets for three selectable objects in the [catalogue](output/main/README.md) and the holder folder. Both use the OOBB P1S preset with a 0.4 mm nozzle, a 0.2 mm layer, 30% infill and automatic tree supports. Check bridges and trapped support material before printing. The [previous P1S project](source_file/print_profiles/original_p1s.3mf) retains its original single mesh and support settings.
5. `working_render.py` builds the studio views. `working_documentation.py` uses the production meshes and nominal hardware to build cumulative views, individual piece records, READMEs, parts CSV and the [assembly guide](parts/oobb_holder_motor_pump_submersible_jt_500/ASSEMBLY.md). The PDF and viewer link directly to GitHub. Printed aliases require a separate oom.lt index refresh.
6. `working_validate.py` checks triangle data and placement in both projects, the printed-piece checksums, inventory, links and embedded downloads. `components/instructions/validate_browser.py` also checks navigation, touch and desktop layouts and saves review images.

## Fit checks

The supplied [pump drawing](source_file/pump_dimension_reference.png) gives the body envelope and rear projection. Port centres, fin footprints and the body outline are approximate. Compare the actual pump and connector with the openings. Inspect the underside inlets in both orientations. The [digital measurements](verification.json) leave physical fit, water flow and strength for a bench test.
