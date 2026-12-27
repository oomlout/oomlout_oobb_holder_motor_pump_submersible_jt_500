# JT-500 maintenance

Start with [the build and verification guide](CATALOGUE_BUILD.md). Edit the geometry and illustrated sequence in [config/part_details/oobb_holder_motor_pump_submersible_jt_500](config/part_details/oobb_holder_motor_pump_submersible_jt_500). Keep the original pump mesh and drawing as reference inputs. Use the project_base stages and the shared OOBB presentation colours. The standalone files under part_1, part_2 and part_3 identify the base, clamp and cover respectively.

Run `python action_make_all.py --slice` with assertions enabled and inspect the booklet and both plate checks before publishing. The established holder measurements and the inlet, nut and screw checks are specific to this design. Preserve them when updating the catalogue code. Report any changes to physical clearances separately from digital slice results.
