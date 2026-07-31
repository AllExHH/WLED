# ESP32-S3 WLED Multi-Universe Controller

Vollständiges Open-Hardware-Design für einen professionellen WLED LED-Controller.

## Übersicht

```
                   ┌──────────────────────────────────────────────────────────────┐
                   │            ESP32-S3 WLED Multi-Universe Board                │
                   │                                                              │
  10–28V DC ──┬── │── Verpolschutz ── Polyfuse ── MP2315 (3,3V/2A) ── ESP32-S3 │
              │   │                       │                                       │
              │   │              12V Abgriff ──────────────────── 2× PC-Lüfter  │
              │   │                                                               │
              │   │  ┌── UART1 ── SP3485 ──┬── RJ45 #1 (RS485_A/B + 12V/2A)   │
              │   │  ├── UART2 ── SP3485 ──┤  RJ45 #2                           │
              │   │  ├── SC16IS752 #1 ─────┤  RJ45 #3, #4                       │
              │   │  ├── SC16IS752 #2 ─────┤  RJ45 #5, #6                       │
              │   │  └── SC16IS752 #3 ─────┴── RJ45 #7, #8                      │
              │   │                                                               │
              │   │  W5500 SPI ── RJ45+Magnetics ──────────────── 100 Mbit LAN  │
              │   │  INMP441 I2S ──────────────────────────────── Mikrofon       │
              │   │  I2C Bus ──────────────────── SSD1306 OLED                  │
 USB-C ───── │── │  │              ├── BME280 Temp/Humi/Druck                   │
              │   │  │              └── 2× INA3221 Strom/Spannung               │
              └── │── 8× RJ45-Stromversorgung 12V/2A je Stecker ──── Fixtures  │
                  └──────────────────────────────────────────────────────────────┘
```

## Spezifikationen

| Parameter | Wert |
|-----------|------|
| MCU | ESP32-S3-WROOM-1-N16R8 (16 MB Flash, 8 MB OPI-PSRAM) |
| Versorgung | 10–28 V DC, max. 5 A gesamt |
| Board-Spannung | 3,3 V / 2 A (MP2315 Schaltregler) |
| **RS485-Ausgänge** | **8× Kanäle (DMX512, Modbus, DALI)** |
| **RJ45-Stecker** | **8× (je 1 RS485-Kanal + 12V/2A Strom)** |
| Strom je RJ45 | **max. 2 A (3 Pins parallel, Cat5e-konform)** |
| Ethernet | W5500, 10/100 Mbit, SPI |
| Mikrofon | INMP441, I2S |
| Umwelt | BME280 (Temp., Feuchte, Luftdruck) |
| Leistungsmessung | 2× INA3221 (6 Kanäle: VIN, 2×LED-Gruppe, 3.3V, 2×Lüfter) |
| Display | SSD1306 0,96" OLED 128×64 (steckbar) |
| Lüfter | 2× PC 3-pin 12V mit MOSFET-PWM + Tachometer |
| LED-Ausgänge direkt | 4× (GPIO 35–38, RMT, Level-Shift auf 5V) |
| USB | USB-C Native ESP32-S3 CDC |
| PCB-Empfehlung | 4 Lagen, 120 × 100 mm, 2oz Kupfer |

## RJ45-Belegung (alle 8 Stecker identisch)

```
RJ45 Pin 1 (Weiß/Orange) ── RS485_A  (+, non-inverting)
RJ45 Pin 2 (Orange)       ── RS485_B  (−, inverting)
RJ45 Pin 3 (Weiß/Grün)   ─┐
RJ45 Pin 4 (Blau)          ├── +12V  (3 Adern parallel = max. 2A)
RJ45 Pin 5 (Weiß/Blau)   ─┘
RJ45 Pin 6 (Grün)         ─┐
RJ45 Pin 7 (Weiß/Braun)   ├── GND   (3 Adern parallel = max. 2A Rückleiter)
RJ45 Pin 8 (Braun)        ─┘

Kabeltyp: Cat5e / Cat6  (T568B Belegung)
Max. Strom: 1,5A bei Standard Cat5e (0,5A/Ader), 2A bei Cat6 (0,75A/Ader)
Max. Länge: 50m für RS485 + Stromversorgung kombiniert
```

## RS485-Kanal-Zuweisung

| RJ45 | RS485-Kanal | UART | DE-Steuerung | GPIO TX | GPIO RX |
|------|------------|------|-------------|---------|---------|
| J1 | CH1 | ESP32 UART1 | GPIO 3 (direkt) | GPIO 1 | GPIO 2 |
| J2 | CH2 | ESP32 UART2 | GPIO 6 (direkt) | GPIO 4 | GPIO 5 |
| J3 | CH3 | SC16IS752 #1 UART-A | PCF8574 P0 | SC1 | SC1 |
| J4 | CH4 | SC16IS752 #1 UART-B | PCF8574 P1 | SC1 | SC1 |
| J5 | CH5 | SC16IS752 #2 UART-A | PCF8574 P2 | SC2 | SC2 |
| J6 | CH6 | SC16IS752 #2 UART-B | PCF8574 P3 | SC2 | SC2 |
| J7 | CH7 | SC16IS752 #3 UART-A | PCF8574 P4 | SC3 | SC3 |
| J8 | CH8 | SC16IS752 #3 UART-B | PCF8574 P5 | SC3 | SC3 |

## Projektdateien

```
ESP32S3_WLED_Controller/
├── README.md                    ← Diese Datei
├── BOM.md                       ← Vollständige Stückliste (~57€ Bauteilkosten)
├── pinout.md                    ← GPIO-Belegung ESP32-S3
├── led_fixture_reference.md     ← Referenzdesign LED-Fixture (5V/3A)
├── kicad/
│   ├── ESP32S3_WLED.kicad_pro   ← KiCad 7 Projektdatei
│   ├── ESP32S3_WLED.kicad_sch   ← Root-Schematic (hierarchisch)
│   ├── ESP32S3_WLED.kicad_sym   ← Custom Symbol-Library
│   ├── sym-lib-table            ← Symbol-Bibliothek-Tabelle
│   ├── fp-lib-table             ← Footprint-Bibliothek-Tabelle
│   └── sheets/
│       ├── power_supply.kicad_sch    ← MP2315 Netzteil, Schutzschaltung
│       ├── esp32_core.kicad_sch      ← ESP32-S3 Modul, alle GPIO-Zuweisungen
│       ├── rs485.kicad_sch           ← 8× RS485 + 8× RJ45 + SC16IS752 + PCF8574
│       ├── ethernet_usb.kicad_sch    ← W5500 + USB-C
│       ├── sensors_display.kicad_sch ← BME280, OLED, INMP441, 2× INA3221
│       └── fans.kicad_sch            ← 2× PC-Lüfter MOSFET-Steuerung
```

## Schutzfunktionen

| Funktion | Implementierung |
|----------|----------------|
| Verpolungsschutz | P-Kanal MOSFET (AO3401) am Eingang |
| Überstromschutz Eingang | PTC Polyfuse 5A (MF-R500) |
| RS485 Blitzschutz | TVS-Dioden SMBJ5.0A an A/B je Kanal |
| RS485 Power Schutz | PTC Polyfuse 2A (MF-R200) je RJ45-Kanal |
| USB ESD | PRTR5V0U2X Dual-TVS auf D+/D− |
| Lüfter Freilauf | Schottky SS14 je Lüfterkanal |

## PCB-Fertigungshinweise

- **Lagen**: 4 (Top Signal + GND-Plane + 3.3V/12V-Plane + Bottom Signal)
- **Kupfergewicht**: 2 oz (70 µm) für ausreichende Stromtragfähigkeit
- **Leiterbreiten Strom**: 1,5 mm für 2A-Pfade, 2,5 mm für 5A-Eingang
- **RS485 Differential**: 100 Ω Impedanz, parallel geführt, min. 0,3 mm Breite
- **Antenne**: Freihaltefläche um ESP32-S3-WROOM-1 Antenne einhalten
- **RJ45**: Randseitig platzieren, alle 8 in einer Reihe (einfachste Verkabelung)
- **Hersteller**: JLCPCB 4-Lagen ca. 12€/2 Stück

## WLED-Konfiguration

```
RS485/DMX Ausgänge in WLED:
  LED-Profil: DMX
  UART: für CH1=UART1, CH2=UART2; CH3-8 via SC16IS752 (Software-Erweiterung)
  Baud: 250000 (DMX512 Standard)
  
Ethernet (W5500):
  wled.h: #define WLED_USE_ETHERNET
  WLED unterstützt W5500 nativ
  
Mikrofon (INMP441):
  Sound Reactive WLED: I2S Microphone Mode
  SDA: I2S (nicht I2C), BCLK/WS/SD-Pins konfigurieren

Sensoren (BME280, INA3221):
  I2C Usermod aktivieren
  INA3221: Custom Usermod notwendig (Strom-/Spannungsanzeige)
```
