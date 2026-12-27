# Project instructions

## OOBB documentation and scenes

Start at [README_AI.md](README_AI.md) and open the matching full ID under `parts/`. Read its inputs before editing. Edit the full-ID YAML in `config/part_details/` and preserve its taxonomy. Keep physical piece numbers stable. Use named lists, explicit append calls and editable kwargs defaults. Run populate, working_oomp and the affected working stages through the project build.

Confirm the pump orientation and that the support ledges land between inlet slots. Check the 3 mm space below the fins.

Keep real workshop photos first. Show the actual assembly in use in Blender and identify illustrative props. Use sourced OOMP hex bolts for M6, countersunk M3 screws in countersinks and M3 socket caps on flat seats. Keep general plates mechanical. Record model origins and check scale, seating and clearance.

Refresh with `python working_showcase.py` or add `--render` after a scene edit. Run `python working_showcase.py --check` and test the changed ID's Python example. Preserve manual notes outside the workshop markers and publish individual files.
