# Robo — full robot bill of materials

Whole-robot BOM, mechanical and electrical, for one robot (reference build: **robot2**, Pi 5; Pi 4 differences
noted). This file says **what to buy, print and modify**. Where each part connects in software terms (I²C addresses,
GPIO pins, boot settings, calibration) is in `robo-software/hardware/HARDWARE.md`.

- Motor/power HAT component BOM: `pcb/production/revA/robo_motor_pcb_revA-BOM.csv`; board design: `pcb/README.md`.
- Tank base vendor docs: `README.md`, "Tank base vendor documentation".

**TBD** = not recorded yet.

---

## 1. Mechanical

### 1.1 Tank base

| # | Qty | Item | Part | Notes |
|---|---|---|---|---|
| M1 | 1 | Tracked chassis kit, **single layer** | **Hiwonder Suspension Track Chassis** ([Amazon B0CPJFY3BS](https://www.amazon.com/dp/B0CPJFY3BS); [hiwonder.com](https://www.hiwonder.com/products/suspended-shock-absorbing-tracked-chassis?variant=40378709835863)) — 27.3 × 19.3 × 9.4 cm, 1.4 kg, 10 kg payload, 35° climb | The kit's STM32 controller is **not used**; it would work, but Robo drives the motors from its own HAT (E6) |
| M2 | 2 | Drive motor (in M1) | Hiwonder **520 encoder DC gear motor**, 12 V, 45:1, 150 ±10 rpm, stall 1.5 A / 0.5 N·m, 6 mm D-shaft, Hall encoder | One per side. Encoders read by the Auto pHAT (E5) |

### 1.2 Pan/tilt head

| # | Qty | Item | Part | Notes |
|---|---|---|---|---|
| M3 | 1 | Pan/tilt kit | **Adafruit Mini Pan-Tilt Kit, [#1968](https://www.adafruit.com/product/1968)** — needs hand modifications (write-up **TBD**). Alternative: **Adafruit [#1967](https://www.adafruit.com/product/1967)** (pre-built) | Carries the camera, 8×8 ToF, IR LEDs and laser via the printed `cameramount.FCStd` |
| M4 | 2 | Servo horns + screws | Come with the servos (E13) | |

### 1.3 3D-printed parts (FreeCAD sources in `CAD/`)

Print settings (material, layer height, infill, orientation) **TBD**. CAD notes: `README.md`, "CAD notes".

| # | Qty | File | Part |
|---|---|---|---|
| P1 | 1 | `body.FCStd` | Main body on the tank base |
| P2 | 1 | `electronics_shelf.FCStd` | Internal shelf for the Pi and HAT stack |
| P3 | 1 | `bottom_battery_holder.FCStd` | Battery holder, lower deck |
| P4 | 1 | `top_cover_front.FCStd` | Top cover, front |
| P5 | 1 | `top_cover_back.FCStd` **or** `top_beer_holder.FCStd` | Top cover, rear (plain or cup/can-holder variant) |
| P6 | 2 (verify) | `tank_wheel_adapter.FCStd` | Fix for the tank treads falling off (details **TBD**) |
| P7 | 1 | `cameramount.FCStd` | Pan/tilt head mount: camera + 8×8 ToF |
| P8 | 1 | `8x8adapter.FCStd` | VL53L5CX carrier on the head |
| P9 | 1 | `laser-mount.FCStd` | Laser holder on the head |

### 1.4 Fasteners (detail last)

A mix of **M2.5, M3 and M4** screws of varying lengths. Known so far:

| # | Qty | Item | Notes |
|---|---|---|---|
| F1 | 4 | M2.5 standoff, Pi → motor HAT | Pi 5: 16 mm, clears the Active Cooler. Pi 4 with the P165-A: length **TBD** |
| F2 | 4 | M2.5 standoffs, motor HAT → Auto pHAT | Length **TBD** |
| F3 | TBD | M2.5 / M3 / M4 screws: printed parts, sensor boards, body to chassis | Sizes and counts **TBD** |

---

## 2. Electrical

### 2.1 Compute

| # | Qty | Item | Part | Notes |
|---|---|---|---|---|
| E1 | 1 | Single-board computer | **Raspberry Pi 5, 16 GB** (robot2) | Pi 4 with ≥ 4 GB also supported (robot1) |
| E2 | 1 | Pi cooler, Pi 5 | Raspberry Pi 5 Active Cooler | Fan controlled by the Pi |
| E2a | 1 | Pi cooler, Pi 4 | **Geekworm P165-A embedded heatsink with fan, 8 mm** ([Amazon B07Z3Q417K](https://www.amazon.com/dp/B07Z3Q417K)) | Fan plugged into the **5 V and GND pins of a spare servo output on the Auto pHAT** (E5), so it runs whenever the hat has 5 V; not software-controlled |
| E3 | 1 | microSD card | **SanDisk 64 GB Extreme PRO microSDXC**, A2, U3/V30 ([Amazon B09X7BYSFG](https://www.amazon.com/dp/B09X7BYSFG)) | |
| E4 | 1 | Edge TPU (optional) | **Google Coral USB Accelerator** ([Seeed Studio product page](https://www.seeedstudio.com/Coral-USB-Accelerator-p-2899.html), for reference) | Discontinued by Google — buy while available. Software falls back to the CPU without it |

### 2.2 HATs

| # | Qty | Item | Part | Notes |
|---|---|---|---|---|
| E5 | 1 | Servo / IMU / encoder HAT | **[SparkFun Auto pHAT for Raspberry Pi](https://www.sparkfun.com/sparkfun-auto-phat-for-raspberry-pi.html)** (PCA9685 servo driver, ICM-20948 IMU, dual encoder reader) | **Modified** — see §2.8. The IMU is this board's; no separate IMU |
| E6 | 1 | Motor / power HAT | **Robo motor HAT rev A** (custom) | Order from `pcb/production/revA/`. Carries both motor drivers and the battery-voltage monitor |
| E7 | — | HAT mating connectors | 7× Molex 22-01-3027, 14× 08-50-0160 crimps, 1× AMASS XT30U-F, Qwiic cables | Listed in `pcb/production/revA/README.md` |
| E8 | TBD | 40-pin stacking extenders (build up the Pi / HAT stack) | **Frienda 2×20 extra-tall female stacking header, 0.1" pitch** (8-pack; [Amazon B084Q4W1PW](https://www.amazon.com/dp/B084Q4W1PW)) | Plug-in risers between boards to gain height; separate from the motor HAT's soldered-in J40. Number per robot and where they go **TBD** |

### 2.3 Sensors and camera

| # | Qty | Item | Part | Notes |
|---|---|---|---|---|
| E9 | 2 | Floor / obstacle ToF | **Adafruit VL53L4CD, [#5396](https://www.adafruit.com/product/5396)** | Front, pitched down |
| E10 | 1 | 8×8 ToF | **SparkFun Qwiic Mini ToF Imager VL53L5CX, [SEN-19013](https://www.sparkfun.com/sparkfun-qwiic-mini-tof-imager-vl53l5cx.html)** | On the head |
| E11 | 1 | Camera | **INNO-MAKER CAM-MIPI9281RAW-V2** (OV9281 mono global shutter), stock 2.8 mm lens ([Amazon B09WTP5GZH](https://www.amazon.com/dp/B09WTP5GZH) — listing has variants) | Manual: `datasheets/CAM-MIPIOV9281-V2-User-Manual-V1.2.pdf` |
| E11a | 1 | Camera cable, Pi 5 | **ZDE CSI FPC cable, 15 ↔ 22 pin, 30 cm** (2-pack; [Amazon B0DQBHNT9C](https://www.amazon.com/dp/B0DQBHNT9C)) | |
| E11b | 1 | Camera cable, Pi 4 | **Raspberry Pi camera cable, 15 ↔ 15 pin, 50 cm** (6-pack; [Amazon B089LM5D1T](https://www.amazon.com/dp/B089LM5D1T)) | 50 cm because it is **folded to reverse the pinout**, which uses up length |

### 2.4 Head actuators and lights

| # | Qty | Item | Part | Notes |
|---|---|---|---|---|
| E13 | 2 | Pan / tilt servos | **SG90 9 g micro servo** (3-pack; [Amazon B0FJQZSFMS](https://www.amazon.com/dp/B0FJQZSFMS)). Alternative: **Adafruit [#169](https://www.adafruit.com/product/169)** (TowerPro SG92R, same size) | **Known issue: the pan servo oscillates.** Replacement bought: **Adafruit [#1143](https://www.adafruit.com/product/1143)** (metal gear) — may need mechanical mods to fit; not fitted yet. Earlier candidate: [Amazon B0BWJ4RKGV](https://www.amazon.com/dp/B0BWJ4RKGV). A servo change means redoing the head calibration (`robo-software/hardware/head_calibration_procedure.md`) |
| E14 | 2 | IR LED boards | From the **Weewooday OV5647 IR night camera kit, 2 sets** ([Amazon B08QFN1XDH](https://www.amazon.com/dp/B08QFN1XDH)) — only the LED boards are used | 4 boards per kit, so 2 spares. Plug into HAT J4 / J5 |
| E15 | 1 | Laser | **HiLetgo 5 V 650 nm 5 mW red dot laser, 6 mm head** (10-pack; [Amazon B071FT9HSV](https://www.amazon.com/dp/B071FT9HSV)) | In `laser-mount.FCStd`; plugs into HAT J9 |

### 2.5 Audio

| # | Qty | Item | Part | Notes |
|---|---|---|---|---|
| E16 | 1 | USB microphone | **Youmi mini USB 2.0 microphone** ([Amazon B01MQ2AA0X](https://www.amazon.com/dp/B01MQ2AA0X)) | The software finds it by its USB name, "USB PnP Sound Device"; check a substitute reports the same |
| E16a | 1 | USB extension, ~1 ft, A male → A female | Model **TBD** | Brings the mic up to the top of the robot |
| E17 | 1 | USB speaker | **Mini USB stereo speaker** ([Amazon B075M7FHM1](https://www.amazon.com/dp/B075M7FHM1)); same speaker as **[SparkFun Mini USB Stereo Speaker](https://www.sparkfun.com/mini-usb-stereo-speaker.html)** and **Adafruit [#3369](https://www.adafruit.com/product/3369)** | |

### 2.6 Power

| # | Qty | Item | Part | Notes |
|---|---|---|---|---|
| E18 | 4 (Pi 5) / 2 (Pi 4) | Battery packs | **Tenergy 12 V 2000 mAh NiMH, bare leads**, 10 cells in series (2-pack; [Amazon B09LX94XM7](https://www.amazon.com/dp/B09LX94XM7)) | All in **parallel**. Pi 5: 4 packs, 8000 mAh, about **2 h**. Pi 4: 2 packs, 4000 mAh, about **2 h** |
| E19 | 1 | Parallel battery harness → XT30U-F | Wire gauge **TBD** | Feeds HAT J2 and the buck. No fuse yet — consider adding one |
| E20 | 1 | 5 V buck regulator | **UCTRONICS 9–36 V → 5 V 5 A buck, dual USB-A output** ([Amazon B07XXWQ49N](https://www.amazon.com/dp/B07XXWQ49N)) | One regulator for the whole robot, no USB-PD. **Little headroom:** see note below |
| E21 | 1 | Pi power cable | **USB-A → USB-C, 6"** (standard) | Buck → Pi |
| E22 | 1 | Auto pHAT 5 V feed | **TBD** — part of the hat modification (§2.8, H3) | |
| E23 | 1 | 5 V lead, buck → motor HAT J1 | KK 254 2-pin (E7) | |
| E24 | 1 | Charger | **14 V 2 A DC power supply, UL listed, 10 DC tips** ([Amazon B08Z39PTQM](https://www.amazon.com/dp/B08Z39PTQM)) | See note below. Charging connector on the robot **TBD** |

**Buck headroom (E20).** 5 A is enough for the robot's typical draw but leaves little margin at peaks. Rough
estimates, not measurements: Pi 5 under load 1.5–2.5 A, Coral up to ~0.5 A, speaker 0.2–0.5 A at volume, camera
~0.2 A, servos 0.1–0.25 A each moving (up to ~0.7 A each stalled), IR LEDs + laser ~0.4 A. That is about 3–4 A
typical and 5 A or more when everything peaks together. A low-cost 5 A module may not hold 5 A continuously when
warm, and the USB-A cable drops some voltage. Measure the 5 V rail under peak load before changing anything; if it
sags, use a larger buck or a second one for the Pi.

**Charging (E24).** A plain constant-voltage supply, not a smart charger. **14 V = 1.40 V/cell**, below a full NiMH
charge on purpose: not quite 100%, but safer, and simple to build. **The supply's current limit protects the packs**;
any replacement must be current-limited too. The Pi draws about 0.6 A while charging, leaving ~1.4 A for the packs:
Pi 4 (2 packs) about 0.7 A each (0.35 C), Pi 5 (4 packs) about 0.35 A each (0.18 C).

### 2.7 Wiring

| # | Qty | Item | Notes |
|---|---|---|---|
| W1 | 2 | Motor leads → HAT J6 / J7 | KK 254 crimped |
| W2 | 2 | Encoder leads → Auto pHAT encoder inputs | Connector **TBD** |
| W3 | 3 | ToF XSHUT wires | Pins in `HARDWARE.md` §1 |
| W4 | TBD | Qwiic cables, I²C chain | Lengths **TBD** |
| W5 | 2 | IR LED leads → HAT J4 / J5 | KK 254 crimped; run through the pan/tilt |
| W6 | 2 | Servo extension leads, if used | Length **TBD** |

### 2.8 SparkFun Auto pHAT modifications

The Auto pHAT (E5) is not used stock. Do these before fitting it.

| # | Modification | Why | Status |
|---|---|---|---|
| H1 | **Cut jumper JP4** ("isolate Pi 5V header from HAT power") | Otherwise the hat's 5 V is fed onto the Pi's header 5 V pins, a second feed that bypasses the Pi's USB-C input stage | Done 2026-11-22 |
| H2 | **Bypass the hat's fuse** | Removes the fuse's voltage drop and trips from the servo 5 V path | Done 2026-11-22. Method **TBD** |
| H3 | **5 V power input** without the old USB-C splitter | | Write-up **TBD**: where the 5 V goes in, wire, connector |
| H4 | IMU data-ready interrupt → Pi GPIO7 | Used by the IMU driver | Bodge wire or on-board? **TBD** |

---

## 3. Charge dock

Deferred. `CAD/charge-dock*.FCStd` are untracked drafts.

---

## 4. Open items

1. **Write-ups:** Auto pHAT mods (§2.8: H2 method, H3 power input, H4 interrupt); pan/tilt kit hand mods (M3) and
   whether its own servos or the SG90s are fitted; wheel-adapter fix for the treads (P6); fitting the #1143 servos.
2. **Charging connector** on the robot, and whether there is a power switch.
3. **Battery harness** wire gauge; consider a fuse.
4. **Check the charger's current limit:** confirm the 14 V supply holds about 2 A as its voltage droops, rather
   than shutting down or cycling. With the Pi drawing less than 0.6 A (off or idle), more current goes into the
   packs (up to ~1 A each with 2 packs), and a weaker pack in parallel takes more than its share.
5. **Measure the 5 V rail under peak load** (E20 note).
6. **Small parts:** mic USB extender, encoder connector, Qwiic and servo lead lengths, print settings.
7. **Fasteners:** sizes and counts — last.
8. **Charge dock:** deferred.
