# 01 - RFID Access Control with LCD

[← Back to portfolio](../../README.md) · [Wiring diagram](diagram.svg) · [Watch 11s walkthrough](../../videos/01-RFID-Access-Control.mp4)


An ESP32-based access control system that reads RFID cards using the MFRC522 module and displays authentication status on a 16x2 I2C LCD.

![Circuit Diagram](diagram.svg)

## Overview

This project demonstrates a simple but practical access-control flow: scan a card, compare its UID against an authorized list, and show a clear welcome/denied message on the LCD. It is a good foundation for door locks, attendance systems, and secure entry prototypes.

## Components

| Component | Qty | Purpose |
|---|---:|---|
| ESP32 Dev Board | 1 | Main controller |
| MFRC522 RFID Reader | 1 | Reads RFID card/tag UID |
| RFID Card/Tag (13.56 MHz) | 1+ | Authentication credential |
| 16x2 I2C LCD (0x27) | 1 | User feedback display |
| Jumper wires | - | Connections |
| Breadboard / PCB | 1 | Prototyping |

## Pin Connections

| MFRC522 Pin | ESP32 Pin | Notes |
|---|---|---|
| SDA/SS | GPIO 5 | SPI chip select |
| SCK | GPIO 18 | SPI clock |
| MOSI | GPIO 23 | SPI MOSI |
| MISO | GPIO 19 | SPI MISO |
| RST | GPIO 2 | Reset |
| 3.3V | 3.3V | **Do not use 5V** |
| GND | GND | Common ground |

| LCD Pin | ESP32 Pin |
|---|---|
| SDA | GPIO 21 |
| SCL | GPIO 22 |
| VCC | 5V/VIN |
| GND | GND |

## How It Works

1. ESP32 initializes SPI for MFRC522 and I2C for the LCD.
2. LCD shows "Your Card please".
3. When a card is presented, the UID is read and printed to Serial.
4. The UID is compared with `authorizedUID`.
5. LCD displays **Welcome Home** or **Wrong identity...** for 2 seconds.
6. Reader halts the card and waits for the next scan.

## Setup

1. Install Arduino IDE / PlatformIO and ESP32 board support.
2. Install libraries: `MFRC522`, `LiquidCrystal_I2C`.
3. Wire components as per the table above.
4. Update `authorizedUID[]` with your card's UID (check Serial Monitor).
5. Upload `rfid_access_control.ino` to ESP32.

## Serial Output Example

```text
RFID Access Control Ready
UID tag:  0B 23 9B 15
Access granted
```

## Future Improvements

- Store multiple authorized UIDs in EEPROM/SPIFFS.
- Add relay/solenoid lock control on successful auth.
- Log access events to SD card or cloud.
- Add buzzer for denied access feedback.

---
**Author:** Swadhin Biswas  
**Email:** swadhinbiswas.cse@gmail.com  
**GitHub:** [swadhinbiswas](https://github.com/swadhinbiswas)
