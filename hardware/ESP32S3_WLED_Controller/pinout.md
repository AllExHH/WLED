# ESP32-S3-WROOM-1-N16R8 GPIO-Belegung

> GPIO 26–32 = intern OPI-PSRAM (R8-Variante) — am Modul **nicht** verfügbar!

## Vollständige Pin-Tabelle

| GPIO | Richtung | Funktion | Peripheral | Pull | Anmerkung |
|------|----------|----------|------------|------|-----------|
| 0 | IN | BOOT_BUTTON | – | 10k↑ | Strapping: HIGH=Normal-Boot |
| 1 | OUT | RS485_CH1_TX | UART1_TX | – | |
| 2 | IN | RS485_CH1_RX | UART1_RX | – | |
| 3 | OUT | RS485_CH1_DE | GPIO | 10k↓ | Strapping+DE; LOW beim Boot = Empfang |
| 4 | OUT | RS485_CH2_TX | UART2_TX | – | |
| 5 | IN | RS485_CH2_RX | UART2_RX | – | |
| 6 | OUT | RS485_CH2_DE | GPIO | 10k↓ | |
| 7 | IN | SC16IS752_IRQ | GPIO | 10k↑ | Open-Drain IRQ aller 3 SC16IS752 |
| 8 | I/O | I2C_SDA | I2C0 | 4k7↑ | Bus: OLED, BME280, INA3221×2, PCF8574 |
| 9 | OUT | I2C_SCL | I2C0 | 4k7↑ | |
| 10 | OUT | SPI_CS_W5500 | SPI2 | – | W5500 Chip-Select, aktiv LOW |
| 11 | OUT | SPI_MOSI | SPI2 | – | Gemeinsamer Bus: W5500+SC16IS752×3 |
| 12 | OUT | SPI_CLK | SPI2 | – | |
| 13 | IN | SPI_MISO | SPI2 | – | |
| 14 | OUT | SPI_CS_SC1 | SPI2 | – | SC16IS752 #1 → RS485 CH3, CH4 |
| 15 | OUT | SPI_CS_SC2 | SPI2 | – | SC16IS752 #2 → RS485 CH5, CH6 |
| 16 | OUT | SPI_CS_SC3 | SPI2 | – | SC16IS752 #3 → RS485 CH7, CH8 |
| 17 | IN | W5500_INT | GPIO | 10k↑ | W5500 Interrupt, aktiv LOW |
| 18 | OUT | W5500_RST | GPIO | 10k↑ | W5500 Reset, aktiv LOW |
| 19 | I/O | USB_D− | USB | – | Native USB, ESD-Schutz PRTR5V0U2X |
| 20 | I/O | USB_D+ | USB | – | Native USB |
| 21 | IN | USER_BUTTON | GPIO | 10k↑ | Taste gegen GND |
| 26–32 | – | INTERN | OPI-PSRAM | – | Nicht verfügbar am Modul! |
| 35 | OUT | LED_DATA_1 | RMT_CH0 | – | 5V Level-Shift SN74AHCT125 |
| 36 | OUT | LED_DATA_2 | RMT_CH1 | – | 5V Level-Shift |
| 37 | OUT | LED_DATA_3 | RMT_CH2 | – | 5V Level-Shift |
| 38 | OUT | LED_DATA_4 | RMT_CH3 | – | 5V Level-Shift |
| 39 | IN | I2S_SD | I2S0 | – | INMP441 Datensignal |
| 40 | OUT | I2S_SCK | I2S0 | – | INMP441 Bit-Clock |
| 41 | OUT | I2S_WS | I2S0 | – | INMP441 Word-Select (L/R) |
| 42 | IN | FAN2_TACH | PCNT | 10k↑ | Lüfter 2 Drehzahl |
| 43 | OUT | UART0_TX | UART0 | – | Debug-Serial / USB-CDC |
| 44 | IN | UART0_RX | UART0 | – | Debug-Serial |
| 45 | OUT | FAN1_PWM | LEDC | 10k↓ | Strapping: LOW=VDD_SPI 3.3V ✓ |
| 46 | OUT | FAN2_PWM | LEDC | 10k↓ | Strapping: LOW=ROM-Ausgabe aktiv ✓ |
| 47 | IN | FAN1_TACH | PCNT | 10k↑ | Lüfter 1 Drehzahl |
| 48 | OUT | RGB_LED | RMT_CH4 | – | WS2812B Status-LED onboard |

## Strapping-Pins Zusammenfassung

| GPIO | Pull beim Boot | Wirkung auf System |
|------|----------------|-------------------|
| 0 | HIGH (10k↑) | SPI-Boot = Normal-Betrieb |
| 3 | LOW (10k↓) | USB-JTAG aktiviert |
| 45 | LOW (10k↓) | VDD_SPI = 3,3 V (für Flash korrekt) |
| 46 | LOW (10k↓) | ROM-Boot-Meldungen aktiviert |

## I2C-Bus Geräte (GPIO 8/9)

| Gerät | I2C-Adresse | Adress-Konfig |
|-------|-------------|---------------|
| SSD1306 OLED | 0x3C | SA0 = GND |
| BME280 | 0x76 | SDO = GND |
| INA3221 #1 | 0x40 | A0=GND, A1=GND |
| INA3221 #2 | 0x41 | A0=VS, A1=GND |
| PCF8574 (RS485 DE) | 0x20 | A0=A1=A2=GND |

## SPI-Bus Geräte (GPIO 10–16)

| GPIO | Gerät | Funktion | Max. Takt |
|------|-------|----------|-----------|
| GPIO 10 | W5500 | Ethernet | 80 MHz |
| GPIO 14 | SC16IS752 #1 | RS485 CH3,4 | 15 MHz |
| GPIO 15 | SC16IS752 #2 | RS485 CH5,6 | 15 MHz |
| GPIO 16 | SC16IS752 #3 | RS485 CH7,8 | 15 MHz |

## PCF8574 Port-Zuweisung (RS485 Richtungssteuerung CH3–8)

| Port | Signal | TX-Pegel | RX-Pegel |
|------|--------|----------|----------|
| P0 | RS485_CH3_DE | HIGH | LOW |
| P1 | RS485_CH4_DE | HIGH | LOW |
| P2 | RS485_CH5_DE | HIGH | LOW |
| P3 | RS485_CH6_DE | HIGH | LOW |
| P4 | RS485_CH7_DE | HIGH | LOW |
| P5 | RS485_CH8_DE | HIGH | LOW |
| P6 | – | n.c. | n.c. |
| P7 | – | n.c. | n.c. |
