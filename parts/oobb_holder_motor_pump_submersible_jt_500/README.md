# JT-500 holder - M3 x 16 mm

<!-- workshop:start -->
[Open assembly guide](https://oomlout.github.io/oomlout_oobb_holder_motor_pump_submersible_jt_500/parts/oobb_holder_motor_pump_submersible_jt_500/assembly/assembly_instructions.html) · [Full assembly guide (PDF)](assembly/assembly_instructions.pdf) · [Print project](working.3mf) · [Print layout](3dpr.stl)

**Before you print** — Check the 15.5 mm roof openings against the outlet and cable connector. Keep the inlet slots clear.

[Recreate this exact design](README_AI.md) · [Project overview](../../README.md)
<!-- workshop:end -->

> AI-generated CAD images and instructions. Errors possible.

## Summary

The retaining base and two-wall clamp capture a JT-500 pump between its rear housing and front face. Four screws enter from the underside and engage nuts loaded into the clamp's side tabs.

Check the port positions and the cable connector against your pump before printing. Physical fit and printed strength remain unverified.

![AI-generated CAD render: JT-500 pump in its holder](assembly/readme/hero.png)

[Project](../../README.md) · [Assembly booklet PDF](assembly/assembly_instructions.pdf) · [Download offline HTML](https://oomlout.github.io/oomlout_oobb_holder_motor_pump_submersible_jt_500/parts/oobb_holder_motor_pump_submersible_jt_500/assembly/assembly_instructions.html) · [Jump to assembly](#assembly)

## Details

![Assembled base, clamp and cover](render_studio.png)

Print the [combined STL](3dpr.stl) once. It contains the 6 mm base plate, two-wall clamp and 3 mm cover in their print orientations. The 5 × 5 base measures 74 × 74 mm. [Editable print layout](3dpr.scad) · [Assembled CAD](assembly.scad)

Turn the pump through 180° to choose the outlet side. Each of the two 15.5 mm roof openings can take the outlet or cable. Underneath, the 4 mm wide ledges rest against solid housing between the three inlets. The feet leave 3 mm beneath the fin tips.

![Rear-face sections showing open inlets and contact with both retaining ledges in each orientation](inlet_clearance.png)

The cover captures six M6 nuts on the 15 mm grid. Curved notches in the clamp leave 15 mm diameter clearance around the two M6 base holes at the flush edge.

[Editable P1S project](working.3mf) · [Plate settings](plates.yaml) · [Parts CSV](assembly/parts.csv) · [Piece index](pieces.json)

Bambu Studio 02.09.02.65 sliced three objects without plate warnings. The assembly colours identify the pieces. The supplied plate uses one PLA slot.

| Replacement piece | Print one | Source | First used |
| --- | --- | --- | --- |
| [Retaining base](part_1/README.md) | [STL](part_1/3dpr.stl) | [SCAD](part_1/3dpr.scad) | Step 1 |
| [Two-wall clamp](part_2/README.md) | [STL](part_2/3dpr.stl) | [SCAD](part_2/3dpr.scad) | Step 3 |
| [Captive nut cover](part_3/README.md) | [STL](part_3/3dpr.stl) | [SCAD](part_3/3dpr.scad) | Step 6 |

## Parts

![AI-generated CAD render: printed parts and pump exploded along the assembly axis](render_exploded.png)

| Hardware for one holder | Quantity | Catalogue identity | OOMP code |
| --- | ---: | --- | --- |
| [M3 x 16 mm countersunk](https://github.com/oomlout/oomp_hardware_screw_version_5/tree/main/parts/hardware_screw_countersunk_hex_head_black_m3_diameter_16_mm_length) | 6 | [hardware_screw_countersunk_hex_head_black_m3_diameter_16_mm_length](https://github.com/oomlout/oomp_hardware_screw_version_5/tree/main/parts/hardware_screw_countersunk_hex_head_black_m3_diameter_16_mm_length) | [5j422v](https://github.com/oomlout/oomp_hardware_screw_version_5/tree/main/parts/hardware_screw_countersunk_hex_head_black_m3_diameter_16_mm_length) |
| [M3 hex nut](https://github.com/oomlout/oomp_hardware_bolt_version_5/tree/main/parts/hardware_nut_m3) | 6 | [hardware_nut_m3](https://github.com/oomlout/oomp_hardware_bolt_version_5/tree/main/parts/hardware_nut_m3) | [3vb5bz](https://github.com/oomlout/oomp_hardware_bolt_version_5/tree/main/parts/hardware_nut_m3) |
| [M6 hex nut](https://github.com/oomlout/oomp_hardware_bolt_version_5/tree/main/parts/hardware_nut_m6) | 6 | [hardware_nut_m6](https://github.com/oomlout/oomp_hardware_bolt_version_5/tree/main/parts/hardware_nut_m6) | [hcpsye](https://github.com/oomlout/oomp_hardware_bolt_version_5/tree/main/parts/hardware_nut_m6) |
| [JT-500 pump](https://github.com/oomlout/oomp_motor_version_5/tree/main/parts/motor_pump_submersible_jt_500) | 1 | [motor_pump_submersible_jt_500](https://github.com/oomlout/oomp_motor_version_5/tree/main/parts/motor_pump_submersible_jt_500) | [46lm1h](https://github.com/oomlout/oomp_motor_version_5/tree/main/parts/motor_pump_submersible_jt_500) |

The table covers one complete holder and pump. Hose, electrical connections and fasteners for attaching the base to another structure are outside this inventory. Use ordinary hex nuts and measure countersunk screws including the head.

## Assembly

[Download the offline page viewer](https://oomlout.github.io/oomlout_oobb_holder_motor_pump_submersible_jt_500/parts/oobb_holder_motor_pump_submersible_jt_500/assembly/assembly_instructions.html) · [Download the A4 booklet](assembly/assembly_instructions.pdf)

### Preparation

- Print the single 3dpr.stl once: it contains the base, clamp and top cover, separated by 10 mm on the bed. Keep all three pieces separate. The assembly.scad file shows their fitted positions.
- Keep the supplied STL orientations: base plate face on the bed with feet upward; clamp on its open side with the pump axis horizontal. Inspect the slicer preview before printing.
- Clear the nut slots, screw bores and water openings. Test that each M3 nut slides fully into its pocket.
- Use four M3 x 16 mm countersunk screws for the base and two M3 x 16 mm countersunk screws for the cover. Both lengths include the head; the linked hex-socket screws use a 2 mm hex key.
- Leave the hose disconnected. Route the free cable end through both clamp and cover before fitting them; check that any fitted connector clears the circular openings. Use either roof opening for the outlet and the other for the cable.

### 1. Place the base

Place the base on its four feet, retaining tongues facing upward and the four screw countersinks facing downward.

[![AI-generated CAD: Place the base](assembly/readme/step_01_thumb.png)](assembly/cards/step_01.png)

### 2. Seat the pump

Choose which side you want the outlet on. Lower the pump onto the two ledges with its outlet and cable up. Check from underneath that the fins enter the windows and all three inlet openings are clear.

[![AI-generated CAD: Seat the pump](assembly/readme/step_02_thumb.png)](assembly/cards/step_02.png)

### 3. Load the nuts and fit the clamp

Slide two M3 nuts into each side of the clamp. Pass the cable through its top opening and lower the clamp over the pump, guiding the outlet through the other opening. Seat both nut tabs against the base.

[![AI-generated CAD: Load the nuts and fit the clamp](assembly/readme/step_03_thumb.png)](assembly/cards/step_03.png)

### 4. Fasten from underneath

Hold the pump and clamp seated while accessing the underside. Insert all four M3 x 16 mm countersunk screws upward into the captive nuts. Start each screw before tightening them evenly until the heads seat; stop when the pump is captured without distorting the printed parts.

[![AI-generated CAD: Fasten from underneath](assembly/readme/step_04_thumb.png)](assembly/cards/step_04.png)

### 5. Load the top nuts

Drop six M6 nuts into the upper roof pockets. Slide one M3 nut into each lower side slot beneath the roof shoulders. Seat every nut flat; keep all six M6 bores clear.

[![AI-generated CAD: Load the top nuts](assembly/readme/step_05_thumb.png)](assembly/cards/step_05.png)

### 6. Encapsulate the nuts

Pass the cable through the cover and lower it over the outlet, with the countersinks upward. Insert two M3 x 16 mm countersunk screws downward through the plate into the lower side-loaded M3 nuts and tighten evenly until the cover seats. Keep all six M6 attachment holes clear.

[![AI-generated CAD: Encapsulate the nuts](assembly/readme/step_06_thumb.png)](assembly/cards/step_06.png)

### Installation

- Check that the pump rear face rests on both retaining tongues and that the fins pass into the water openings.
- Confirm that the top plate captures the pump, all nuts are seated, and the cable and outlet are free of pinching.
- Use the exposed OOBB holes to attach the base to your structure. Choose those attachment fasteners for the mating structure; they are not included in the holder hardware count.
- Keep the underside water openings clear when mounting the holder.
- The cover presents six accessible M6 captive attachment nuts. Keep M6 screw projection below the cover face to at most 8 mm; the holes pass through the roof, so check that projecting bolts clear the pump. Attachment screws are not included in the inventory.

### Regeneration

Run `python action_make_all.py --slice` for the complete build. Edit the [geometry](../../config/part_details/oobb_holder_motor_pump_submersible_jt_500/working.yaml) and [assembly sequence](../../config/part_details/oobb_holder_motor_pump_submersible_jt_500/assembly.yaml). [Build and validation notes](../../CATALOGUE_BUILD.md).
