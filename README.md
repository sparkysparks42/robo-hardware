# Robo hardware

<p align="center"><img src="images/robo.jpg" alt="The Robo tracked robot" width="360"></p>

Mechanical and electrical designs for the Robo robot project, by mike costa <mike@mike-costa.com>.
The runtime software is maintained separately in `robo-software`.

- `CAD/`: editable FreeCAD chassis and mount designs (FreeCAD 1.0).
- `pcb/`: KiCad motor/power board, local symbols/footprints, drawings, BOMs, and manufacturing exports.
- `pcb/production/revA/README.md`: fabrication and assembly details for revision A.
- `BOM.md`: full robot bill of materials, mechanical and electrical.

## CAD notes

- The parts list (what each file is, and how many to print) is in `BOM.md` §1.2.
- Authored in **FreeCAD 1.0** (`1.0R39319`). An older FreeCAD may fail to open them or silently drop features.
- Some internal document labels don't match the filenames, because parts were copied from one another:
  `body.FCStd` shows `tank_top`, `bottom_battery_holder.FCStd` shows `tank_inner4`, `top_cover_back.FCStd` shows
  `tank_top_cover_back_beer`, `top_beer_holder.FCStd` shows `tank_top_cover_back_beer-circle`. **Trust the
  filename**, and don't "fix" a label assuming the file is the wrong part.
- **Mesh exports are not tracked** (`.stl`, `.step`, `.stp`, `.3mf`, `.gcode` and FreeCAD backups are gitignored).
  Regenerate a mesh from its `.FCStd`, so the export and the source can't drift apart.
- `.gitattributes` marks `.FCStd` as binary. Keep it: a `.FCStd` is a ZIP, and a clone with `core.autocrlf = true`
  would otherwise corrupt it.

## Tank base vendor documentation (Hiwonder)

The tracked base is the **Hiwonder Suspension Track Chassis** (see `BOM.md`, M1). Hiwonder publishes its
documentation as shared Google Drive folders; these are Hiwonder's links, not copies in this repo:

- [Product page on hiwonder.com](https://www.hiwonder.com/products/suspended-shock-absorbing-tracked-chassis?variant=40378709835863)
- [Hiwonder Chassis Tutorials](https://drive.google.com/drive/folders/1dkflQOhRtjbGFmN6Wwg76pJ-LJk0xecV) (all Hiwonder chassis)
- [Suspension Track Chassis](https://drive.google.com/drive/folders/13I7Zwmd-UWYVRkBwHwt3de45n7d_1bHt): tutorials, software tools,
  chassis STEP model, specification
- [Suspension Track Chassis Specification.pdf](https://drive.google.com/file/d/1REiPn5OCPdH--kS0-3LqaSYiUiK_z0lf/view)
- [Double-layer chassis assembly video](https://youtu.be/bknJQQXvkq0)

Robo does not use the kit's STM32 controller or Hiwonder's Raspberry Pi wiring: the motors run from the
motor/power HAT below.

## Motor/power HAT

<p align="center">
  <img src="pcb/robo_motor_pcb_3d.png" alt="3D render of the motor/power HAT" width="420">
  <img src="pcb/robo_motor_pcb_top.png" alt="Top view of the motor/power HAT layout" width="420">
</p>

## License

The CAD designs, manufacturing data, drawings, photos, and design documentation are licensed under
**Creative Commons Attribution 4.0 International (CC BY 4.0)**; see `LICENSE`.
Copyright (c) 2026 mike costa <mike@mike-costa.com>.

When sharing designs or adaptations, retain the creator credit and license reference and indicate
changes. Suggested credit: “Robo hardware by mike costa, licensed under CC BY 4.0.”
A link to https://creativecommons.org/licenses/by/4.0/ identifies the license. This suggested wording
is an example, not an additional placement or wording restriction.

The BOM-generation Python helper is software licensed under MIT (`LICENSE-CODE`), identified by
its SPDX header. Third-party component names and trademarks identify parts, not endorsement.
