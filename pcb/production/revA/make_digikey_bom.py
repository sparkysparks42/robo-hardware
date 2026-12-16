# SPDX-FileCopyrightText: 2026 mike costa <mike@mike-costa.com>
# SPDX-License-Identifier: MIT

"""Generate a DigiKey BOM Manager upload (CSV) for the robo motor/power HAT rev A.

Usage: python make_digikey_bom.py [boards]   (default 2)
Upload the CSV at digikey.com -> BOM Manager -> Upload; map columns when prompted.
"""
import csv
import math
import sys

BOARDS = int(sys.argv[1]) if len(sys.argv) > 1 else 2

# (refs, qty per board, manufacturer, MPN, description, min order / round-up)
# Small passives round up to 10 so cut-tape pricing breaks kick in and you have spares.
PARTS = [
    ("A1 A2", 2, "Pololu", "2961", "MAX14870 motor driver carrier", 1),
    ("U1", 1, "Texas Instruments", "INA226AIDGSR", "INA226 I2C power monitor MSOP-10", 1),
    ("U2", 1, "STMicroelectronics", "LD1117S33TR", "3.3V 800mA LDO SOT-223 (AMS1117 pinout)", 1),
    ("Q1 Q2", 2, "onsemi", "NTMD6N02R2G", "Dual N-FET 20V SOIC-8, RDS(on) at 2.5V", 1),
    ("D1-D4", 4, "Vishay", "SS14-E3/61T", "Schottky 40V 1A SMA", 10),
    ("C2 C6", 2, "Panasonic", "EEE-FK1E101AP", "100uF 25V alu electrolytic 8x6.2mm", 1),
    ("C5", 1, "KEMET", "T491B226K010AT", "22uF 10V tantalum case B 3528", 1),
    ("C4", 1, "Samsung Electro-Mechanics", "CL31B106KOHNNNE", "10uF 16V X7R 1206", 10),
    ("C1 C3", 2, "Samsung Electro-Mechanics", "CL21B104KBCNNNC", "100nF 50V X7R 0805", 10),
    ("R1-R4", 4, "Yageo", "RC0805FR-0710KL", "10k 1% 0805", 10),
    ("R5-R8", 4, "Yageo", "RC0805FR-07100KL", "100k 1% 0805", 10),
    ("R9 R10 (DNP)", 2, "Yageo", "RC0805FR-074K7L", "4.7k 1% 0805 - optional I2C pull-ups", 10),
    ("J1 J4 J5 J6 J7 J9 J10", 7, "Molex", "22-05-3021", "KK 254 2-pin RA header", 1),
    ("J2", 1, "AMASS", "XT30PW-M", "XT30 RA PCB male", 1),
    ("J8", 1, "JST", "SM04B-SRSS-TB(LF)(SN)", "Qwiic JST SH 4-pin side entry", 1),
    ("J40", 1, "Adafruit", "1979", "2x20 extra-tall stacking header", 1),
]

# Mating parts for the cable side (not on the board). Included as separate lines.
MATING = [
    ("Cable: KK 254 housings", 7, "Molex", "22-01-3027", "KK 254 2-pin crimp housing", 1),
    ("Cable: KK 254 crimps", 14, "Molex", "0008500160", "KK 254 crimp terminal 22-30 AWG tin", 20),
]


def order_qty(per_board, round_to):
    need = per_board * BOARDS
    return max(round_to, math.ceil(need / round_to) * round_to)


def main():
    out = f"robo_motor_pcb_revA-digikey-{BOARDS}x.csv"
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Quantity", "Manufacturer Part Number", "Manufacturer",
                    "Customer Reference", "Description"])
        for refs, per, mfr, mpn, desc, rnd in PARTS + MATING:
            w.writerow([order_qty(per, rnd), mpn, mfr, refs, desc])
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
