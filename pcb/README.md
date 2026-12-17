# Robo Motor / Power HAT — design

A Raspberry Pi HAT-format board, used on every robot (Pi 4 and Pi 5). It carries the two motor drivers, the
battery-voltage monitor, four switched outputs (2 × "FAN", aux 5 V, aux 3.3 V) and a Qwiic port. It plugs straight
onto the Pi's 40-pin header, and a full-size HAT (the SparkFun Auto pHAT) stacks on top of it.

- KiCad project: `robo_motor_pcb.kicad_sch` / `.kicad_pcb`, schematic PDF `robo_motor_pcb.pdf`. Custom symbols and
  footprints are local: `robo.kicad_sym`, `robo.pretty/`.
- Fabrication files, order settings, assembly notes and the ordering BOM: `production/revA/`.
- **Which GPIO does what, and how the software drives it:** `robo-software/hardware/custom-hat-pcb.md` and
  `robo-software/hardware/HARDWARE.md` §2. This file covers the board itself.

**Schematic style:** every signal is drawn as a wire (one name label per net); power and ground use power symbols
(`GND`, `BAT_IN`, `+5V_EXT`, `+3V3`, `PI_3V3`) with PWR_FLAGs for ERC.

## Form factor and stack-up

- **Board:** 65 × 56.5 mm with R3 corners. 4 × M2.5 holes (2.75 mm drill, 6.2 mm keep-out) at (3.5, 3.5),
  (61.5, 3.5), (3.5, 52.5) and (61.5, 52.5) mm, matching the Pi standoffs. Follows the Raspberry Pi HAT mechanical
  drawing and KiCad's `RaspberryPi-HAT` template.
- **J40 — 2×20 through-hole stacking header**, fitted from the bottom: the **female body is on the bottom** and plugs
  onto the Pi; its long pins come through as **male pins on top** for the next HAT. Pin 1 is at (8.37, 4.77) mm
  (inner row); pin 2 (5 V) is on the edge row.

```text
full-size HAT   (Auto pHAT, plugs onto J40's male pins, ~8.5 mm above this board)
   ▲
this board      top side: every part <= ~7 mm tall
   ▲  J40 stacking header (female body on the bottom)
   ▲  16 mm board-to-board with the Active Cooler (add a 2x20 riser if the header is shorter)
Raspberry Pi    (powered by its own USB-C from the external 5 V regulator)
```

- **Height budget:** the HAT above leaves about 7 mm on our top side, so the connectors are all right-angle and the
  bulk caps are low-profile SMD parts.
- **Bottom side:** only J40. Assembly (flush carriers, tail trimming, J40 orientation): `production/revA/README.md`.
- **Not a formal HAT+:** no ID EEPROM. ID_SD/ID_SC (pins 27/28) are unconnected, as the spec requires. No camera
  or display flex slots, which the spec allows.

## Power

```text
BAT+ ─► J2 (XT30) ─► BAT_IN ─┬─► A1 / A2 VIN (motor drivers)
                             ├─► C2, C6 (100uF bulk), C3
                             └─► U1 INA226 VBUS + IN+/IN- (voltage only)
BAT− ─► J2 ─► GND

ext 5V regulator ─► J1 ─► +5V_EXT ─┬─► J4 FAN1, J5 FAN2, J9 AUX5V   (pin 1; pin 2 switched by Q1/Q2)
                                   └─► U2 AMS1117-3.3 ─► +3V3 ─┬─► U1 INA226 VS
                                                               ├─► J8 Qwiic 3.3V
                                                               └─► J10 AUX3V3 (pin 1; pin 2 switched by Q2)
```

| Rail | Source | Loads | Current |
|---|---|---|---|
| BAT_IN | Battery via J2 (no fuse, no shunt) | A1/A2 VIN, C2/C6/C3, U1 sense | ~3.4 A continuous, 5 A peak (2 motors) |
| +5V_EXT | External 5 V regulator via J1 | J4, J5, J9, U2 | ~0.4 A outputs + aux load + U2 |
| +3V3 | U2 AMS1117-3.3, on this board | U1, Qwiic devices on J8, J10 | U1 < 1 mA; keep Qwiic + J10 well under U2's 1 A (heat: (5 − 3.3) V × I) |
| PI_3V3 | Header pins 1/17 (the Pi's rail) | R1–R4 pull-ups only | µA |
| PI_5V | Header pins 2/4 | not used (no-connect) | — |

- **Separate rails:** +5V_EXT and +3V3 are **not** tied to the header's PI_5V or PI_3V3. The Pi powers itself.
- **No shunt:** U1 is wired with IN+ = IN− = BAT_IN, so it measures **battery voltage only**; current reads about 0.
- **Reverse protection:** each carrier has its own reverse-voltage MOSFET, but U1, C2, C3 and C6 do not. J2 is a keyed
  XT30: **pad 1 = BAT−, pad 2 = BAT+**, matching the footprint's +/− silkscreen.

## Electrical defaults the software relies on

- **EN (A1/A2 ~EN):** active-low with a 100 kΩ pull-down on the carrier, so the driver is enabled by default. The
  Pi's ~50 kΩ pull-up only reaches about 2.2 V, so R1/R2 (10 kΩ to Pi 3V3) hold EN at about 3.0 V: **drivers off**
  until software drives EN low. Driving EN high puts the outputs in high-Z (coast). With the Pi unpowered and the
  battery connected, EN falls low, but PWM is also pulled low on the carrier, so the motors brake rather than drive.
- **~FAULT:** open-drain and floating on the carrier; R3/R4 pull it up to Pi 3V3. Low on over-current or
  over-temperature.
- **PWM:** 100 kΩ pull-down on the carrier, so a floating PWM line brakes.
- **Switched outputs:** R5–R8 (100 kΩ gate pull-downs) keep all four **off** while the Pi boots or is unplugged.
- **Pin choice:** the switch enables leave free SPI (GPIO9–11), the HAT ID pins (GPIO0/1), the UART (14/15) and
  GPIO22/23 (the second I²C bus that works on both Pis). GPIO7 (IMU interrupt) and GPIO16/20/21 (ToF XSHUT) are
  unconnected here and pass straight up J40 to the board above.

## Parts and connectors

The ordering BOM with part numbers and alternates is `production/revA/robo_motor_pcb_revA-BOM.csv`; off-board mating
parts are in `production/revA/README.md`. Notes that are not in the BOM:

- **A1/A2 footprint** (`robo:Pololu_MAX14870_Carrier`): two 1×5 rows 12.7 mm apart (**verify on the part**). Left
  1 PWM, 2 DIR, 3 ~FAULT, 4 ~EN, 5 GND; right 6 VM (NC), 7 M1, 8 M2, 9 VIN, 10 GND. 1.7 A continuous / 2.5 A peak.
- **U1:** INA226 at I²C `0x41` (A0 = VS, A1 = GND).
- **C5:** the AMS1117 needs ESR for stability: keep a tantalum, don't swap in a ceramic.
- **Q1** switches FAN1/FAN2, **Q2** switches AUX5V/AUX3V3. Any substitute must have RDS(on) rated at V_GS = 2.5 V.
- **D1–D4:** flyback, from each switched output (anode) to its supply (cathode).
- **R9/R10 (DNP):** optional I²C pull-ups. The Pi already has 1.8 kΩ on GPIO2/3; fit only for a long Qwiic chain.
- **Right-angle KK 254 footprint** (`robo:Molex_KK-254_22-05-3021_1x02_P2.54mm_Horizontal`) is custom: pads from
  KiCad's vertical KK footprint, body about 6.4 mm tall, outline approximate — **verify against the Molex drawing**.
  Mating housing 22-01-3027 with 08-50-0160 crimps, about 4 A per contact.
- **Qwiic back-powering:** a Qwiic device runs from this board's +3V3. With the Pi off and 5 V on, it can back-power
  the Pi's I²C lines through their pull-ups (same trade-off as U1).

| Ref | Pins | Purpose | Edge |
|---|---|---|---|
| J1 | 1 +5V, 2 GND | 5 V in from the external regulator | left |
| J2 | 1 BAT−, 2 BAT+ | Battery in (XT30) | right |
| J4, J5 | 1 +5V, 2 switched GND | "FAN1/FAN2" outputs, Q1 (used for the head IR LEDs) | bottom |
| J6, J7 | 1 M1, 2 M2 | Left / right motor | left |
| J8 | 1 GND, 2 3.3V, 3 SDA, 4 SCL | Qwiic, from on-board +3V3 | right |
| J9 | 1 +5V, 2 switched GND | Aux 5 V output, Q2 (laser) | bottom |
| J10 | 1 +3V3, 2 switched GND | Aux 3.3 V output, Q2 | bottom |
| J40 | Pi pinout | Pi below, HAT above | top |

## Board layout

- **Top edge:** J40, with R1–R4 just below it near the EN/FAULT pins, and Q1 + R5/R6 at the top-left.
- **Middle:** A1 and A2 side by side, control row (pins 1–5) facing the header, power row facing down; C2 and C6
  under each power row.
- **Bottom edge:** all four switched outputs (J4, J5, J9, J10) with D1–D4 (2 × 2) and Q2 + R7/R8 above them.
  Left edge: J1 and J6/J7, with U2/C4/C5 bottom-left. Right edge: J2 and J8 next to U1/C1.
- **Camera flex slot:** closed 5 × 16 mm slot (rounded ends) at x 49.4–54.4, y 38.5–54.5 mm, between the Pi 5's two
  CAM/DISP connectors (scaled from the Pi 5 drawing — **check against a real board**). Thread the camera cables
  through before plugging into the Pi. Silkscreen "CAM".
- **4 layers:** F.Cu signals, In1 solid GND, In2 **split power plane**, B.Cu signals. In2 regions (mm): **+3V3** top
  band (y < 18.5; U1, C1, C5, J8, U2 tab); **BAT_IN** middle/right (A1/A2 VIN, C2/C3/C6, J2 +); **+5V_EXT** left
  strip + bottom band (J1, U2 in, C4, output pin 1s, D1–D3). Zones: 0.3 mm clearance, 0.5 mm thermal spokes.
  J10/D4 (+3V3 inside the 5 V region) are fed by a 0.8 mm track. With 0.5 oz inner copper, consider solid
  connections on J2 and the drivers' VIN pads.
- **Net classes:**

  | Class | Nets | Track | Clearance | Via | Rating (1 oz outer, IPC-2221, 10 °C rise) |
  |---|---|---|---|---|---|
  | Power | `BAT_IN` | 2.0 mm | 0.15 mm | 1.0 / 0.5 mm | ~3.5 A (plus the In2 plane) |
  | Motor | `MOT_*_A/B` | 1.0 mm | 0.2 mm | 0.8 / 0.4 mm | ~2.4 A |
  | Switched | `*_SW`, `+5V_EXT`, `+3V3` | 0.8 mm | 0.15 mm | 0.8 / 0.4 mm | ~2 A (requirement ≥ 1 A) |
  | Default | everything else | 0.2 mm | 0.15 mm | 0.6 / 0.3 mm | signals |

  0.15 mm clearance lets the classes reach U1's 0.5 mm-pitch pins. Wide tracks neck down at small pads (U1 VS/VBUS,
  0.2–0.25 mm, µA-level).
