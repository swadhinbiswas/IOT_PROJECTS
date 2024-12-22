# 04 - Gas Leak Detection System

[← Back to portfolio](../../README.md) · [Wiring diagram](diagram.svg) · [Watch 11s walkthrough](../../videos/04-Gas-Leak-Detection-System.mp4)


An ESP32-based gas/smoke detection node using an MQ-series sensor, with local buzzer/LED alarm and Telegram notifications.

![Circuit Diagram](diagram.svg)

## Overview

Gas leaks are dangerous and need fast feedback. This project reads an analog gas sensor value, triggers local alarms when a threshold is exceeded, and sends a Telegram alert for remote awareness.

## Components

| Component | Qty | Purpose |
|---|---:|---|
| ESP32 Dev Board | 1 | Controller + WiFi |
| MQ-2 / MQ-135 Gas Sensor | 1 | Gas/smoke sensing |
| Buzzer | 1 | Audible alarm |
| LED + 220Ω resistor | 1 | Visual alarm |
| Jumper wires, breadboard | - | Prototyping |

## Pin Connections

| Module | Pin | ESP32 |
|---|---|---|
| MQ Sensor | AO | GPIO 34 |
| MQ Sensor | VCC | 5V/VIN |
| MQ Sensor | GND | GND |
| Buzzer | + | GPIO 23 |
| LED | Anode (via resistor) | GPIO 2 |

## Calibration

- MQ sensors need warm-up time.
- Read baseline values in clean air via Serial Monitor.
- Set `gasThreshold` above baseline with margin to avoid false positives.

## Setup

1. Install ESP32 board package and `UniversalTelegramBot` library.
2. Configure WiFi and Telegram credentials.
3. Upload `gas_leak_detection.ino`.
4. Test with a safe, controlled gas/smoke source.

## Safety Disclaimer

This is an educational prototype, **not** a certified safety device. Do not rely on it as your only gas-leak protection system.

---
**Author:** Swadhin Biswas  
**Email:** swadhinbiswas.cse@gmail.com  
**GitHub:** [swadhinbiswas](https://github.com/swadhinbiswas)
