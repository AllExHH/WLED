# LED-Fixture Referenzdesign

Schaltplan für eine LED-Leuchte, die an den WLED Controller angeschlossen wird.

## Verbindung zum Controller-Board

```
Controller-Board                    LED-Fixture
     │                                  │
     ├── RJ45 Pin 1 (RS485_A) ──────────► RS485 Empfänger A
     ├── RJ45 Pin 2 (RS485_B) ──────────► RS485 Empfänger B
     ├── RJ45 Pins 3,4,5 (+12V,2A) ─────► DC-DC Eingang +
     └── RJ45 Pins 6,7,8 (GND) ─────────► DC-DC Eingang -
                                          │
                                          ├── 12V → 5V/3A DC-DC (MP2315 oder LM2596-5)
                                          │         │
                                          │         └── 5V → WS2812B / SK6812 LEDs
                                          │
                                          └── RS485 Daten → kleiner MCU (optional)
                                                           → direkt zu LED-Streifen
```

## Fixture-Schaltplan (ASCII)

```
RJ45-Pin1 (RS485_A) ──────┐
                           ├── SP3485 A/B ── RO (UART-RX) ── zu MCU oder direkt
RJ45-Pin2 (RS485_B) ──────┘    │
                               DE/RE── GND (nur Empfang)
                               VCC ── +3V3 (von DC-DC)

RJ45-Pin3 ─┐
RJ45-Pin4 ─┼── +12V ─── F1 (500mA Polyfuse) ─── C1(100µF) ─┬── MP2315 VIN
RJ45-Pin5 ─┘                                                  └── C2(100nF)

RJ45-Pin6 ─┐
RJ45-Pin7 ─┼── GND ──────────────────────────────── GND-Plane
RJ45-Pin8 ─┘

MP2315 Ausgang: 5V/3A
   +5V ──── C3(470µF) ──── LED_Strip_V+
   GND ──── GND          LED_Strip_GND

LED-Daten: entweder
  Option A: RS485 → MAX485/SP3485 → UART → MCU (z.B. ATtiny85) → LED-Data-Pin
  Option B: Direkt WS2812B mit DMX-Decoder-IC (z.B. DMX512-to-WS2812 bridge)
```

## Stückliste (je Fixture)

| Bauteil | Typ | Gehäuse | Preis |
|---------|-----|---------|-------|
| RS485 Empfänger | SP3485EN-L | SOIC-8 | 0,55 € |
| DC-DC 5V/3A | MP2315GD-Z | SOIC-8-EP | 0,65 € |
| Induktivität | 4,7 µH/3A | SRR1260 | 0,85 € |
| Schottky-Diode | SS34 | SMA | 0,15 € |
| Polyfuse | MF-R050 500mA | 1206 | 0,20 € |
| Kondensator | 470 µF/10V | 8mm THT | 0,30 € |
| Kondensator | 100 µF/10V | 1210 | 0,30 € |
| Kondensatoren | 100nF, 10µF | 0402/0805 | 0,15 € |
| Widerstände | 1kΩ, 10kΩ | 0402 | 0,05 € |
| **Summe** | | | **~3,20 €** |

## DMX512 Konfiguration (über WLED)

WLED sendet DMX512 mit 250 kBaud auf jedem RS485-Ausgang.  
Jedes RS485-Segment kann bis zu 32 Geräte (Fixtures) in Daisy-Chain tragen.

```
Controller ── RJ45 ──[Fixture 1]──[Fixture 2]──...──[Fixture N] ── 120Ω Abschluss
              RS485   Adresse 1   Adresse 2           Adresse N
              12V
```

**Maximale Kabellänge**: 1200 m bei 250 kBaud (RS485 Standard)  
**Empfohlene Länge pro Segment**: < 100 m für sichere Funktion ohne Repeater

## Kabelempfehlung

| Eigenschaft | Empfehlung |
|-------------|-----------|
| Kabeltyp | Cat5e oder Cat6 (geschirmt = STP bevorzugt) |
| Max. Länge | 50 m für 2A Strom + RS485 |
| Strombelastung | 3× 0,5A = 1,5A je Richtung (3 Paare parallel) |
| Stecker | Standard RJ45 Cat5e mit T568B-Belegung |

**Hinweis**: Bei langen Kabelstrecken (>20m) empfiehlt sich eine lokale Stromversorgung direkt an der Fixture statt Stromeinspeisung über das Kabel.
