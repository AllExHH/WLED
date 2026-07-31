#!/usr/bin/env python3
"""
ESP32-S3 WLED Controller - PCB Automatic Component Placement
============================================================
Platziert alle Footprints in funktionalen Gruppen auf dem 160x140mm Board.

VORAUSSETZUNG: Zuerst in KiCad 10 "Update PCB from Schematic" ausführen!
  1. ESP32S3_WLED.kicad_sch in KiCad öffnen
  2. ERC prüfen (Inspect > Electrical Rules Checker)
  3. PCB-Editor öffnen (Tools > Open PCB in Board Editor)
  4. Tools > Update PCB from Schematic (F8) - Footprints importieren
  5. Dieses Skript ausführen:

AUSFÜHREN:
  "C:\\Program Files\\KiCad\\10.0\\bin\\python.exe" place_components.py

NACH dem Skript in KiCad:
  1. Placement überprüfen und feintunen
  2. Interactive Router für Traces (X-Taste)
  3. Edit > Fill All Zones (B-Taste) für Kupferfüllung
  4. Inspect > Design Rules Checker (DRC)
"""

import sys
import os

# KiCad Python-Pfade (Windows + Linux Fallbacks)
KICAD_PATHS = [
    r"C:\Program Files\KiCad\10.0\bin\Lib\site-packages",
    r"C:\Program Files\KiCad\9.0\bin\Lib\site-packages",
    r"C:\Program Files\KiCad\8.0\bin\Lib\site-packages",
    "/usr/lib/python3/dist-packages",
    "/usr/local/lib/python3/dist-packages",
    "/usr/share/kicad/scripting",
]

for path in KICAD_PATHS:
    if os.path.exists(path) and path not in sys.path:
        sys.path.insert(0, path)

try:
    import pcbnew
    print(f"pcbnew geladen: KiCad {pcbnew.Version()}")
except ImportError:
    print("FEHLER: pcbnew nicht gefunden!")
    print('Ausführen mit: "C:\\Program Files\\KiCad\\10.0\\bin\\python.exe" place_components.py')
    sys.exit(1)

BOARD_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ESP32S3_WLED.kicad_pcb")

# Zähler für Statistik
_placed = 0
_missing = 0

def mm(v):
    return pcbnew.FromMM(v)

def place(board, ref, x, y, angle_deg=0, back=False):
    global _placed, _missing
    fp = board.FindFootprintByReference(ref)
    if fp is None:
        print(f"  [WARN] {ref:12s} nicht gefunden")
        _missing += 1
        return
    fp.SetPosition(pcbnew.VECTOR2I(mm(x), mm(y)))
    try:
        fp.SetOrientationDegrees(angle_deg)
    except AttributeError:
        fp.SetOrientation(pcbnew.EDA_ANGLE(angle_deg, pcbnew.DEGREES_T))
    if back:
        fp.Flip(fp.GetPosition(), True)
    print(f"  [OK]  {ref:12s} → ({x:6.1f}, {y:6.1f}) {angle_deg}°")
    _placed += 1

def main():
    global _placed, _missing

    print(f"\nLade Board: {BOARD_PATH}")
    if not os.path.exists(BOARD_PATH):
        print("FEHLER: Board-Datei nicht gefunden!")
        print("Prüfe ob der Pfad korrekt ist.")
        sys.exit(1)

    board = pcbnew.LoadBoard(BOARD_PATH)
    p = lambda ref, x, y, a=0, b=False: place(board, ref, x, y, a, b)

    # ================================================================
    # POWER SECTION — linke Kante, oben
    # Stromversorgung: Eingang → Polyfuse → Verpolschutz → MP2315 → 3.3V
    # ================================================================
    print("\n--- POWER SUPPLY (links oben) ---")
    p("J11",      3,  18, 90)    # Stromeingang 12V Schraubklemme/Buchse (linke Kante)
    p("F9",      10,  14)        # MF-R500 5A Eingangspolyfuse
    p("Q1",      16,  14)        # AO3401A P-MOSFET Verpolschutz
    p("U1",      22,  14)        # MP2315 Buck Converter SOT-23-8 (NOTE: U1 might be ESP32, check)
    p("L1",      28,  14)        # Spule / Induktor
    p("D_PS1",   28,  20)        # SS34 Freilaufdiode
    p("C_BST",   22,  20)        # Bootstrap-Kondensator
    p("R_FB1",   16,  20)        # 82.5k Feedbackteiler oben
    p("R_FB2",   16,  24)        # 47k Feedbackteiler unten
    p("C1",      33,  14)        # 100µF Ausgangs-Bulk
    p("C2",      33,  19)        # 22µF Ausgangskondensator
    p("C3",      22,  26)        # 10µF Eingangskondensator
    p("LED9",    33,  24)        # Betriebsanzeige-LED grün
    p("R_LED",   28,  27)        # LED Vorwiderstand

    # ================================================================
    # CURRENT MONITORING — linke Seite, Mitte
    # 2x INA3221 für Strom/Spannungsmessung aller Kanäle
    # ================================================================
    print("\n--- CURRENT MONITORING (links, Mitte) ---")
    p("U_INA1",  18,  52)        # INA3221 #1 (0x40): VIN + LED-Gruppen 1+2
    p("U_INA2",  18,  72)        # INA3221 #2 (0x41): Board + Lüfter 1+2
    p("R_S1",    8,   46)        # 10mΩ/2W VIN Shunt
    p("R_S2",    8,   52)        # 22mΩ/1W LED-Gruppe 1 Shunt
    p("R_S3",    8,   58)        # 22mΩ/1W LED-Gruppe 2 Shunt
    p("R_S4",    8,   66)        # 100mΩ/0.25W Board Shunt
    p("R_S5",    8,   72)        # 100mΩ/0.25W Lüfter 1 Shunt
    p("R_S6",    8,   78)        # 100mΩ/0.25W Lüfter 2 Shunt
    p("C4",      28,  48)        # INA3221 #1 Entkopplungskondensator
    p("C5",      28,  68)        # INA3221 #2 Entkopplungskondensator

    # ================================================================
    # SC16IS752 SPI-UART EXPANDER — linkes Drittel, Mitte
    # 3x Dual-UART Expander für RS485-Kanäle 3-8
    # ================================================================
    print("\n--- SC16IS752 UART-EXPANDER (links-Mitte) ---")
    p("U15",     48,  26)        # SC16IS752 #1: CH3/CH4 (SPI_CS_SC1)
    p("Y3",      60,  22)        # 16MHz Quarz #1
    p("C_Y3A",   56,  22)        # 22pF Lastkondendsator Y3 Pin1
    p("C_Y3B",   64,  22)        # 22pF Lastkondensator Y3 Pin2
    p("C6",      58,  26)        # 100nF Entkopplung U15

    p("U16",     48,  58)        # SC16IS752 #2: CH5/CH6 (SPI_CS_SC2)
    p("Y4",      60,  54)        # 16MHz Quarz #2
    p("C_Y4A",   56,  54)        # 22pF Lastkondensator Y4 Pin1
    p("C_Y4B",   64,  54)        # 22pF Lastkondensator Y4 Pin2
    p("C7",      58,  58)        # 100nF Entkopplung U16

    p("U17",     48,  90)        # SC16IS752 #3: CH7/CH8 (SPI_CS_SC3)
    p("Y5",      60,  86)        # 16MHz Quarz #3
    p("C_Y5A",   56,  86)        # 22pF Lastkondensator Y5 Pin1
    p("C_Y5B",   64,  86)        # 22pF Lastkondensator Y5 Pin2
    p("C8",      58,  90)        # 100nF Entkopplung U17

    # ================================================================
    # PCF8574 I2C GPIO EXPANDER — links unten
    # DE-Steuerleitungen für RS485-Kanäle 3-8
    # ================================================================
    print("\n--- PCF8574 I2C EXPANDER (links-unten) ---")
    p("U18",     48, 112)        # PCF8574 (0x20): P0-P5 = CH3-CH8 DE
    p("C_U18",   58, 112)        # 100nF Entkopplung
    p("R_I2C_SDA2", 40, 108)    # 4.7k I2C SDA Pull-up
    p("R_I2C_SCL2", 44, 108)    # 4.7k I2C SCL Pull-up

    # ================================================================
    # ESP32-S3 CORE — Mitte des Boards
    # WROOM-1-N16R8: 18.5mm × 25.5mm Modul
    # Antenne zeigt nach oben (Kante y≈42 frei halten!)
    # ================================================================
    print("\n--- ESP32-S3 CORE (Mitte) ---")
    p("U19",     80,  60)        # ESP32-S3-WROOM-1-N16R8 (U19 from sheets check)
    # Strapping-Widerstände
    p("R_GPIO0", 68,  48)        # 10k Pull-up GPIO0 (Boot-Modus)
    p("R_GPIO3", 68,  52)        # 10k Pull-down GPIO3 (JTAG/UART)
    p("R_GPIO45",68,  56)        # 10k Pull-down GPIO45 (Spannung-Strapping)
    p("R_GPIO46",68,  60)        # 10k Pull-down GPIO46 (Spannung-Strapping)
    # Buttons
    p("SW_RST",  68,  42)        # RESET Taster
    p("SW_BOOT", 75,  42)        # BOOT/FLASH Taster
    p("SW_USER", 82,  42)        # User-Taster (frei programmierbar)
    p("R_BTN",   72,  46)        # Taster-Widerstand
    p("R_GP",    78,  46)        # GPIO-Widerstand
    # Entkopplung ESP32
    p("C_ESP1",  68,  65)        # 100nF ESP32 Entkopplung 1
    p("C_ESP2",  72,  65)        # 10µF ESP32 Bulk-Entkopplung
    # Debug + LED Header
    p("J15",     68,  35)        # Debug UART Header 2x3 (TX/RX/GND)
    p("J16",     80,  35)        # LED-Daten Header (RMT-Ausgänge)

    # ================================================================
    # W5500 ETHERNET — rechte Mitte oben
    # LQFP-48, 25MHz Quarz, RJ45 an oberer Kante
    # ================================================================
    print("\n--- W5500 ETHERNET (rechts-oben) ---")
    p("U2",     115,  35)        # W5500 LQFP-48 Ethernet Controller
    p("Y2",     126,  26)        # 25MHz Quarz für W5500
    p("C_X1",   122,  26)        # 22pF Lastkondensator Y2 Pin1
    p("C_X2",   130,  26)        # 22pF Lastkondensator Y2 Pin2
    p("R1",     108,  28)        # 100nF Entkopplung W5500
    p("R2",     108,  32)        # 100nF Entkopplung W5500
    p("R3",     108,  36)        # 1µF Entkopplung W5500
    p("R_INT",  122,  42)        # 10k INT Pull-up
    p("R_RST",  126,  42)        # 10k RST Pull-up
    p("R_EN",   120,  38)        # Enable-Widerstand W5500
    p("J9",     128,   9,  0)    # Ethernet RJ45 mit Magnetics (obere Kante)
    # W5500 SPI-Verbindung über R4-R6 (impedanzangepasst wenn nötig)
    p("R4",     108,  40)        # SPI MOSI
    p("R5",     108,  44)        # SPI MISO
    p("R6",     108,  48)        # SPI CLK

    # ================================================================
    # USB-C — obere Kante, Mitte-Links
    # GCT USB4085, PRTR5V0U2X ESD-Schutz
    # ================================================================
    print("\n--- USB-C (obere Kante) ---")
    p("J10",     95,   5, 90)    # USB-C Receptacle (obere Kante, 90° gedreht)
    p("D_USB1",  90,  18)        # PRTR5V0U2X Dual-TVS D+
    p("D_USB2",  96,  18)        # (falls 2 separate TVS verwendet)
    p("R_CC1",   88,  14)        # 5.1k CC1 Pull-down
    p("R_CC2",   94,  14)        # 5.1k CC2 Pull-down

    # ================================================================
    # SP3485 RS485 TRANSCEIVERS — zwischen Expander und RJ45
    # U3/U4: direkt an ESP32 UART1/2 (CH1, CH2)
    # U5-U10: an SC16IS752 Expander (CH3-CH8)
    # ================================================================
    print("\n--- SP3485 RS485 TRANSCEIVERS (Mitte-rechts) ---")
    # CH1 + CH2 (direkt ESP32 UART1/2) — Mitte des Boards
    p("U3",     108,  60)        # SP3485 CH1 (ESP32 UART1, GPIO4/5)
    p("U4",     108,  73)        # SP3485 CH2 (ESP32 UART2, GPIO6/7)
    p("C_U3",   108,  56)        # 100nF Entkopplung U3
    # CH3 + CH4 (SC16IS752 #1, U15)
    p("U5",     108,  22)        # SP3485 CH3 (U15 TXA/RXA)
    p("U6",     108,  34)        # SP3485 CH4 (U15 TXB/RXB)
    # CH5 + CH6 (SC16IS752 #2, U16)
    p("U7",     108,  84)        # SP3485 CH5 (U16 TXA/RXA)
    p("U8",     108,  96)        # SP3485 CH6 (U16 TXB/RXB)
    # CH7 + CH8 (SC16IS752 #3, U17)
    p("U9",     108, 108)        # SP3485 CH7 (U17 TXA/RXA)
    p("U10",    108, 120)        # SP3485 CH8 (U17 TXB/RXB)

    # ================================================================
    # TVS DIODEN — SMBJ5.0A, je 2 pro RS485-Kanal (D3-D18)
    # Direkt zwischen SP3485 A/B-Leitungen und GND
    # ================================================================
    print("\n--- TVS DIODEN SMBJ5.0A (D3-D18) ---")
    tvs = [
        ("D3",  122, 60), ("D4",  122, 62),   # CH1
        ("D5",  122, 73), ("D6",  122, 75),   # CH2
        ("D7",  122, 22), ("D8",  122, 24),   # CH3
        ("D9",  122, 34), ("D10", 122, 36),   # CH4
        ("D11", 122, 84), ("D12", 122, 86),   # CH5
        ("D13", 122, 96), ("D14", 122, 98),   # CH6
        ("D15", 122,108), ("D16", 122,110),   # CH7
        ("D17", 122,120), ("D18", 122,122),   # CH8
    ]
    for ref, x, y in tvs:
        p(ref, x, y)

    # ================================================================
    # PTC POLYFUSES — MF-R200, 2A pro RS485-Kanal (F1-F8)
    # ================================================================
    print("\n--- PTC POLYFUSES MF-R200 (F1-F8) ---")
    fuses = [
        ("F1", 131, 61), ("F2", 131, 73),
        ("F3", 131, 23), ("F4", 131, 35),
        ("F5", 131, 85), ("F6", 131, 97),
        ("F7", 131,109), ("F8", 131,121),
    ]
    for ref, x, y in fuses:
        p(ref, x, y)

    # ================================================================
    # TERMINIERUNGS- UND BIAS-WIDERSTÄNDE
    # 120Ω Abschluss + 620Ω Bias pro Kanal
    # ================================================================
    print("\n--- RS485 TERMINIERUNG + BIAS ---")
    term = [
        ("R_T1", 139, 61), ("R_T2", 139, 73),
        ("R_T3", 139, 23), ("R_T4", 139, 35),
        ("R_T5", 139, 85), ("R_T6", 139, 97),
        ("R_T7", 139,109), ("R_T8", 139,121),
        ("R_B1A",143, 60), ("R_B1B",143, 62),
    ]
    for ref, x, y in term:
        p(ref, x, y)

    # ================================================================
    # RJ45 RS485 KONNEKTOREN — rechte Kante (J1-J8)
    # Je 16mm Pitch, Pinbelegung: 1-2=RS485, 3-5=+12V, 6-8=GND
    # ================================================================
    print("\n--- RJ45 RS485 KONNEKTOREN (rechte Kante, J1-J8) ---")
    for i, ref in enumerate(["J1","J2","J3","J4","J5","J6","J7","J8"]):
        y = 12 + i * 16
        p(ref, 152, y)

    # ================================================================
    # SENSOREN + DISPLAY — unterer Bereich
    # BME280, INMP441, SSD1306 Header
    # ================================================================
    print("\n--- SENSOREN + DISPLAY (unten) ---")
    p("U_BME",  65, 118)         # BME280 Temp/Feuchte/Druck (I2C 0x76)
    p("C_BME",  65, 124)         # 100nF BME280 Entkopplung
    p("U_MIC",  80, 118)         # INMP441 I2S Mikrofon
    p("C_MIC",  80, 124)         # 100nF INMP441 Entkopplung
    p("J14",    95, 130)         # SSD1306 OLED Header (I2C + 3.3V + GND)
    # I2C Pull-ups für Sensoren (zusätzliche auf Sensors-Sheet)
    p("R_SDA",  60, 112)         # 4.7k SDA Pull-up
    p("R_SCL",  64, 112)         # 4.7k SCL Pull-up

    # ================================================================
    # LÜFTER-SEKTION — untere Mitte
    # 2x 12V PC 3-Pin Lüfter mit MOSFET PWM und Tachometer
    # ================================================================
    print("\n--- LÜFTER (unten-Mitte) ---")
    p("J12",    42, 133)         # FAN1 3-Pin Lüfter-Header (12V/GND/TACH)
    p("J13",    56, 133)         # FAN2 3-Pin Lüfter-Header
    p("Q2",     42, 122)         # AO3400A N-MOSFET FAN1 PWM (GND-seitig)
    p("Q3",     56, 122)         # AO3400A N-MOSFET FAN2 PWM (GND-seitig)
    p("D1",     42, 118)         # SS14 Freilaufdiode FAN1
    p("D2",     56, 118)         # SS14 Freilaufdiode FAN2
    p("R1",     46, 125)         # 100Ω Gate-Widerstand Q2 (FAN1)
    p("R2",     60, 125)         # 100Ω Gate-Widerstand Q3 (FAN2)
    p("R3",     48, 128)         # 10k Pull-down FAN1 PWM (sichere Startbedingung)
    p("R4",     62, 128)         # 10k Pull-down FAN2 PWM
    p("R5",     48, 131)         # 10k Pull-up FAN1 TACH (Open-Drain)
    p("R6",     62, 131)         # 10k Pull-up FAN2 TACH

    # ================================================================
    # ZUSAMMENFASSUNG
    # ================================================================
    total = _placed + _missing
    print(f"\n{'='*55}")
    print(f"Platzierung abgeschlossen:")
    print(f"  Platziert: {_placed}/{total}")
    if _missing:
        print(f"  Nicht gefunden: {_missing} Komponenten")
        print(f"  → Prüfe ob 'Update PCB from Schematic' ausgeführt wurde")
        print(f"  → Oder Referenzbezeichner im Skript anpassen")
    print(f"{'='*55}")

    board.Save(BOARD_PATH)
    print(f"\nBoard gespeichert: {BOARD_PATH}")

    print("""
Nächste Schritte in KiCad 10:
  1. Board neu laden (falls bereits offen)
  2. Placement prüfen + feintunen
     - RJ45 J1-J8 müssen genau am rechten Board-Rand sitzen
     - J9 (ETH-RJ45) an oberer Kante
     - J10 (USB-C) an oberer Kante
  3. Routing:
     - Zuerst Versorgungsleitungen (+3V3, +12V, GND) auf F.Cu
     - Dann SPI-Bus (kurze, direkte Leitungen zum ESP32)
     - RS485 A/B als Differenzpaar (0.3mm, 100Ohm)
     - USB D+/D- als Differenzpaar (0.25mm, matched length)
     - Signalleitungen zuletzt
  4. 'B' drücken → Kupferzonen füllen
  5. Inspect > Design Rules Checker (DRC)
  6. File > Fabrication Outputs > Gerbers (für JLC/PCBWay)
""")

if __name__ == "__main__":
    main()
