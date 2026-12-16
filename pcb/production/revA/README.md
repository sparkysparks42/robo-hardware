# Robo Motor / Power HAT — rev A manufacturing package

Generated 2026-10-19 (KiCad 10.0.6) from the board as committed together with this package. DRC: 0
errors, 0 unconnected, 0 schematic-parity issues (7 cosmetic warnings: six 0.7 mm silkscreen labels
and one label touching J9's outline). ERC: 0. The "CAM" slot label is on the top silkscreen, just above the slot.

## Files

| File | What |
|---|---|
| `robo_motor_pcb_revA-gerbers.zip` | **Upload this to the fab.** Gerbers (4 copper, mask, paste, silk, outline), Excellon drill (PTH + NPTH separate), drill maps, Gerber job file |
| `gerbers/` | Same files, unzipped |
| `robo_motor_pcb_revA-BOM.csv` | Ordering BOM with manufacturer part numbers and alternates |
| `robo_motor_pcb_revA-bom-kicad.csv` | Raw KiCad BOM (as in the schematic) |
| `robo_motor_pcb_revA-pos.csv` | Pick-and-place / centroid (mm, both sides, DNP excluded) — only needed for assembly service |
| `robo_motor_pcb_revA-schematic.pdf` | Schematic |
| `robo_motor_pcb_revA-assembly-top.pdf` / `-bottom.pdf` | Assembly drawings (fab + silk; DNP parts crossed out; bottom is mirrored) |

## PCB order settings

| Setting | Value |
|---|---|
| Layers | **4** |
| Stack-up order | L1 F.Cu (signal) / L2 In1 **GND plane** (`*-GND.g1`) / L3 In2 **split power plane** (`*-PWR.g2`) / L4 B.Cu (signal) |
| Board size | 65 × 56.5 mm, R3 corners (Raspberry Pi HAT) |
| Thickness | 1.6 mm |
| Copper | 1 oz outer; **1 oz inner recommended** (BAT_IN reaches J2/driver VIN pads through 0.5 mm thermal spokes on In2) |
| Min track / space | 0.2 mm / 0.15 mm |
| Min via | 0.6 mm pad / 0.3 mm drill (also 1.0/0.5 on BAT_IN) |
| Holes | PTH 0.3–1.9 mm; 4× NPTH 2.7 mm (M2.5 mounting) |
| Internal cut-out | Closed 5 × 16 mm camera-cable slot (part of the Edge.Cuts outline — not a drilled slot) |
| Surface finish | HASL lead-free or ENIG (ENIG preferred for the 0.5 mm-pitch INA226) |
| Mask / silk | Any (e.g. green / white), silkscreen top + bottom |
| Vias | Tented is fine |

## Assembly notes

- **J40 goes in from the bottom.** The female body plugs onto the Pi, and the long pins stick up
  through the top as the male header for the next HAT. Solder it on the top side. With the Pi 5
  Active Cooler, use 16 mm M2.5 standoffs (Raspberry Pi recommends 15–16 mm).
- **Height limit on top is about 7 mm** (a full-size HAT sits above). Solder A1/A2 (Pololu
  carriers) **flush** with the header spacer removed. Use the low-profile C2/C6 listed.
- **R9/R10 are DNP** (optional I²C pull-ups).
- Polarised parts: C2/C6 (+ marked), C5 (tantalum, pad 1 = +), D1–D4 (band = cathode = pad 1),
  J2 XT30 (+/− on silkscreen).
- **Trim the through-hole tails on the bottom** to about 2 mm (Active Cooler clearance).

## Off-board items to order (not on the PCB BOM)

| Qty | Item | Part |
|---|---|---|
| 7 (+spares) | KK 254 2-pin crimp housing (mates J1, J4–J7, J9, J10) | Molex 22-01-3027 |
| 14 (+spares) | KK 254 crimp terminals, 22–30 AWG, tin | Molex 08-50-0160 (08-50-0114 is obsolete) |
| 1 | XT30 female, cable side (battery lead) | AMASS XT30U-F |
| as needed | Qwiic cable (JST SH 4-pin) | e.g. SparkFun Qwiic cables |
| 4 | M2.5 × 16 mm standoffs, Pi → this board | — |
| 8 | M2.5 screws (or standoffs for the HAT above) | — |

Part numbers were checked against distributor listings where noted in the BOM. Confirm stock and
the exact dimensions of the C2/C6 capacitor before ordering.

`make_digikey_bom.py [boards]` writes a DigiKey BOM Manager upload. Check DigiKey's
auto-substitutions against the BOM's "do not accept" notes before ordering.
