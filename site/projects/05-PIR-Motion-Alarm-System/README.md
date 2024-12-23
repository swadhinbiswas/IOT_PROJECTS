# 05 - PIR Motion Alarm System

[← Back to portfolio](../../README.md) · [Wiring diagram](diagram.svg) · [Watch 11s walkthrough](../../videos/05-PIR-Motion-Alarm-System.mp4) · [Wokwi simulation](diagram.json)


A simple motion-detection alarm using a PIR sensor, buzzer, and LED. Ideal for learning digital sensor input and basic alarm logic.

![Circuit Diagram](diagram.svg)

## Overview

The PIR sensor detects infrared changes caused by movement. When motion is detected, the ESP32/Arduino drives a buzzer and LED for immediate local alert.

## Components

| Component | Qty | Purpose |
|---|---:|---|
| ESP32 / Arduino | 1 | Microcontroller |
| PIR Motion Sensor (HC-SR501) | 1 | Motion detection |
| Buzzer | 1 | Audible alert |
| LED + 220Ω resistor | 1 | Visual alert |
| Jumper wires | - | Connections |

## Pin Connections

| Module | Pin | MCU Pin (example) |
|---|---|---|
| PIR | OUT | GPIO 13 |
| PIR | VCC | 5V/3.3V (per module) |
| PIR | GND | GND |
| Buzzer | + | GPIO 12 |
| LED | Anode | GPIO 14 |

## How It Works

1. PIR output goes HIGH when motion is detected.
2. MCU reads the digital signal.
3. Buzzer and LED are activated for the alert duration.
4. Serial monitor logs detection events.

## Setup

1. Wire components and confirm PIR module voltage.
2. Adjust PIR sensitivity and time delay potentiometers.
3. Upload `pir_motion_alarm.ino`.
4. Open Serial Monitor at 115200.

## Future Improvements

- Add Telegram/WiFi notification.
- Add photo capture on motion (ESP32-CAM).
- Log timestamps to SD card.

---
**Author:** Swadhin Biswas  
**Email:** swadhinbiswas.cse@gmail.com  
**GitHub:** [swadhinbiswas](https://github.com/swadhinbiswas)
