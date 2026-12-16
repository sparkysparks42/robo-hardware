# Robo hardware

<p align="center"><img src="images/robo.jpg" alt="The Robo tracked robot" width="360"></p>

Mechanical and electrical designs for the Robo robot project, by mike costa <mike@mike-costa.com>.
The runtime software is maintained separately in `robo-software`.

- `CAD/`: editable FreeCAD chassis and mount designs (FreeCAD 1.0).
- `pcb/`: KiCad motor/power board, local symbols/footprints, drawings, BOMs, and manufacturing exports.
- `pcb/production/revA/README.md`: fabrication and assembly details for revision A.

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
