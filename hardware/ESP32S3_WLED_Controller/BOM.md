# Bill of Materials — ESP32-S3 WLED Multi-Universe Controller Rev 1.0

> Preise: Schätzwerte bei Einzelstück (Mouser/LCSC). Bei 10+ Stück ca. 40–60% günstiger.

## Hauptkomponenten

| Ref | Bauteil | Wert/Typ | Gehäuse | Menge | Preis (€) | Gesamt | Bestellnummer |
|-----|---------|----------|---------|-------|-----------|--------|---------------|
| U1 | ESP32-S3-WROOM-1-N16R8 | 16MB Flash, 8MB PSRAM | Modul | 1 | 5,50 | 5,50 | LCSC: C2913204 |
| U2 | W5500 | Ethernet SPI 10/100 | QFN-48 | 1 | 2,80 | 2,80 | LCSC: C32843 |
| U3–U5 | SC16IS752IPW | Dual UART SPI/I2C | TSSOP-24 | 3 | 3,20 | 9,60 | Mouser: 771-SC16IS752IPWQ |
| U6 | PCF8574T | I2C GPIO 8-bit | SOIC-16 | 1 | 0,60 | 0,60 | LCSC: C7226 |
| U7–U14 | SP3485EN-L | RS485 3.3V Transceiver | SOIC-8 | 8 | 0,55 | 4,40 | LCSC: C6687 |
| U15–U16 | INA3221AIRGVR | 3-ch Current Monitor | VQFN-16 | 2 | 2,10 | 4,20 | Mouser: 595-INA3221AIRGVT |
| U17 | BME280 | Temp/Humidity/Pressure | LGA-8 | 1 | 2,90 | 2,90 | LCSC: C92489 |
| U19 | MP2315GD-Z | DC-DC 24V→3.3V 2A | SOIC-8-EP | 1 | 0,65 | 0,65 | LCSC: C441684 |
| MK1 | INMP441 | I2S Mikrofon MEMS | LGA-6 | 1 | 1,80 | 1,80 | LCSC: C395681 |

## Stecker & Mechanik

| Ref | Bauteil | Typ | Gehäuse | Menge | Preis (€) | Gesamt |
|-----|---------|-----|---------|-------|-----------|--------|
| J1–J8 | RJ45 8P8C | RS485 + Power 2A | Amphenol 54602-908 | 8 | 0,75 | 6,00 |
| J9 | RJ45 + Magnetics | Ethernet 100 Mbit | HanRun HR911105A | 1 | 1,20 | 1,20 |
| J10 | USB-C Buchse | GCT USB4085 | SMD | 1 | 0,55 | 0,55 |
| J11 | Schraubklemme 2-pol | Eingangsstrom 5A | RM5.08mm | 1 | 0,40 | 0,40 |
| J12–J13 | PC-Lüfter 3-pol | KF2510-3P | 2.54mm | 2 | 0,25 | 0,50 |
| J14 | OLED-Header 4-pol | 1×4 Pin-Header | 2.54mm | 1 | 0,10 | 0,10 |
| J15 | Debug-UART 4-pol | 1×4 Pin-Header | 2.54mm | 1 | 0,10 | 0,10 |
| J16 | LED-Daten 4-pol | 1×4 Pin-Header | 2.54mm | 1 | 0,10 | 0,10 |

## Leistungshalbleiter

| Ref | Bauteil | Typ | Gehäuse | Menge | Preis (€) | Gesamt |
|-----|---------|-----|---------|-------|-----------|--------|
| Q1–Q2 | AO3400A | N-Ch MOSFET 30V 5.7A | SOT-23 | 2 | 0,12 | 0,24 |
| Q3 | AO3401A | P-Ch MOSFET 30V 4A | SOT-23 | 1 | 0,12 | 0,12 |
| D1 | SS34 | Schottky 40V 3A | SMA | 1 | 0,15 | 0,15 |
| D2–D9 | SMBJ5.0A | TVS 5V RS485 Schutz | SMB | 8 | 0,18 | 1,44 |
| D10 | PRTR5V0U2X | USB ESD Schutz Dual | SOT-363 | 1 | 0,35 | 0,35 |
| D11 | SS14 × 2 | Schottky Freilauf Lüfter | SMA | 2 | 0,12 | 0,24 |

## Passive Bauteile

| Bauteil | Wert | Gehäuse | Menge | Gesamt (€) | Verwendung |
|---------|------|---------|-------|------------|------------|
| Widerstand | 10 kΩ | 0402 | 22 | 0,30 | Pull-ups/-downs, Strapping |
| Widerstand | 4,7 kΩ | 0402 | 4 | 0,06 | I2C Pull-ups |
| Widerstand | 1 kΩ | 0402 | 16 | 0,20 | RS485 Bias A/B |
| Widerstand | 120 Ω DNF | 0402 | 8 | 0,10 | RS485 Terminierung (bestückt nach Bedarf) |
| Widerstand | 100 Ω | 0402 | 10 | 0,12 | Gate-Widerstände |
| Widerstand | 82,5 kΩ (0,1%) | 0402 | 1 | 0,12 | MP2315 Spannungsteiler oben |
| Widerstand | 47 kΩ (0,1%) | 0402 | 1 | 0,10 | MP2315 Spannungsteiler unten |
| Widerstand | 10 mΩ / 2W | 2512 | 1 | 0,20 | Shunt INA3221 VIN |
| Widerstand | 22 mΩ / 1W | 2512 | 2 | 0,30 | Shunt INA3221 LED-Gruppen |
| Widerstand | 100 mΩ / 0,25W | 1206 | 3 | 0,20 | Shunt INA3221 Board/Lüfter |
| Widerstand | 5,1 kΩ | 0402 | 2 | 0,04 | USB-C CC-Pins |
| Kondensator | 100 nF / 25V | 0402 | 40 | 0,80 | Entkopplung je IC |
| Kondensator | 10 µF / 10V | 0805 | 15 | 0,45 | Bulk-Entkopplung |
| Kondensator | 100 µF / 10V | 1210 Keramik | 3 | 0,90 | MP2315 Ausgang |
| Kondensator | 100 µF / 25V | THT radial 8mm | 3 | 0,60 | Lüfter + Eingang |
| Kondensator | 1000 µF / 35V | THT radial 10mm | 1 | 0,55 | Eingangspuffer |
| Kondensator | 22 pF | 0402 | 2 | 0,04 | W5500 Quarz-Last |
| Induktivität | 4,7 µH / 3A | Bourns SRR1260 | 1 | 0,85 | MP2315 Speicherdrossel |
| Quarz | 25 MHz | HC-49-SMD | 1 | 0,35 | W5500 Takt |
| Quarz | 16 MHz | HC-49-SMD | 3 | 0,30 | SC16IS752 Takt (1 je IC) |

## Sicherungen

| Ref | Bauteil | Rating | Gehäuse | Menge | Preis (€) | Gesamt |
|-----|---------|--------|---------|-------|-----------|--------|
| F1–F8 | Bourns MF-R200 | PTC 2A / 5A trip | 1206 | 8 | 0,35 | 2,80 |
| F9 | Bourns MF-R500 | PTC 5A / 10A trip | 1812 | 1 | 0,45 | 0,45 |

## Anzeigen

| Ref | Bauteil | Typ | Menge | Preis (€) |
|-----|---------|-----|-------|-----------|
| – | SSD1306 OLED 0,96" | I2C 128×64 (extern) | 1 | 3,50 |
| LED_RGB | WS2812B | SMD 5050 Status-LED | 1 | 0,25 |
| LED9 | LED grün | Power-Anzeige 0402 | 1 | 0,05 |

---

## Kostenzusammenfassung

| Kategorie | Gesamt (€) |
|-----------|-----------|
| Hauptkomponenten | 32,45 |
| Stecker & Mechanik | 8,95 |
| Leistungshalbleiter | 2,54 |
| Passive Bauteile | 5,96 |
| Sicherungen | 3,25 |
| Anzeigen | 3,80 |
| **Summe Platine** | **~57,00** |
| PCB (4-Lagen, 2×, JLCPCB) | ~12,00 |
| Bestückung (Eigenarbeit) | – |
| **Gesamtprojekt** | **~69,00** |

> Externer Preis: OLED-Modul (Steckbar) ~3,50 €, nicht verlötet auf PCB

---

## Einkaufsquellen

| Händler | Empfehlung | URL |
|---------|-----------|-----|
| LCSC | Günstigste SMD-Bauteile, China-Versand | lcsc.com |
| Mouser | Für INA3221, SC16IS752 (original) | mouser.de |
| JLCPCB | PCB-Fertigung + PCBA-Bestückung | jlcpcb.com |
| Reichelt | Schnelle Lieferung DE | reichelt.de |

---

## LED-Fixture Referenzdesign (je Leuchte, nicht auf Controller-PCB)

| Bauteil | Typ | Preis |
|---------|-----|-------|
| RS485 Empfänger | MAX485 o. SP3485 | 0,50 € |
| DC-DC 5V/3A | MP2315 o. LM2596-5 | 0,80 € |
| Kleiner MCU (optional) | ATtiny85 o. ATTINY416 | 0,60 € |
| Kondensatoren | Standard-Set | 0,20 € |
| **Gesamt je Fixture** | | **~2,10 €** |

Die Fixture empfängt 12 V über die RJ45-Stromversorgung (Pins 3,4,5) und den RS485-Daten-Stream (Pins 1,2), wandelt 12 V → 5 V/3 A für WS2812B/SK6812 LEDs.
