# 09 - Smart Door Lock System

[← Back to portfolio](../../README.md) · [Wiring diagram](diagram.svg) · [Watch 11s walkthrough](../../videos/09-Smart-Door-Lock.mp4)


An RFID-based door lock prototype using Arduino/ESP-compatible MCU, MFRC522 reader, servo motor, and status indicators.

![Circuit Diagram](diagram.svg)

## Overview

This project extends the RFID access concept into a physical lock action. Authorized cards unlock the servo for a few seconds; unauthorized scans trigger a red LED and buzzer.

## Components

| Component | Qty | Purpose |
|---|---:|---|
| Arduino Uno/Nano (or ESP32 with pin changes) | 1 | Controller |
| MFRC522 RFID Reader | 1 | Card authentication |
| SG90 Servo Motor | 1 | Lock actuator |
| Green LED + resistor | 1 | Access granted |
| Red LED + resistor | 1 | Access denied |
| Buzzer | 1 | Denied alert |
| External 5V supply (recommended) | 1 | Servo power |

## Pin Connections (Arduino example)

| Module | Pin | Arduino |
|---|---|---|
| MFRC522 | SDA/SS | D10 |
| MFRC522 | RST | D9 |
| MFRC522 | MOSI | D11 |
| MFRC522 | MISO | D12 |
| MFRC522 | SCK | D13 |
| Servo | Signal | D3 |
| Green LED | - | D4 |
| Red LED | - | D5 |
| Buzzer | - | D6 |

> Use common GND. Power servo from a stable 5V source, not directly from USB when possible.

## Setup

1. Install `MFRC522` and `Servo` libraries.
2. Update `authorizedUID[]` with your tag UID.
3. Upload `smart_door_lock.ino`.
4. Test lock/unlock angles and adjust servo positions.

## Safety Note

This is a prototype for learning. Real door locks require mechanical strength, secure key management, and fail-safe design.

---
**Author:** Swadhin Biswas  
**Email:** swadhinbiswas.cse@gmail.com  
**GitHub:** [swadhinbiswas](https://github.com/swadhinbiswas)
