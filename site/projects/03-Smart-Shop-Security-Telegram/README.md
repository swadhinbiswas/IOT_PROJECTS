# 03 - Smart Shop Security System with Telegram Alerts

[← Back to portfolio](../../README.md) · [Wiring diagram](diagram.svg) · [Watch 11s walkthrough](../../videos/03-Smart-Shop-Security-Telegram.mp4) · [Wokwi simulation](diagram.json)


A multi-sensor ESP32 security system that monitors motion, obstacles, distance, and gas/smoke levels, then sends real-time alerts to Telegram.

![Circuit Diagram](diagram.svg)

## Overview

This project combines several sensors into one security node for shops, rooms, or small warehouses. When a threshold is breached, the system activates a buzzer and pushes an alert to a Telegram chat/group.

## Components

| Component | Qty | Purpose |
|---|---:|---|
| ESP32 Dev Board | 1 | WiFi controller + alert logic |
| HC-SR04 Ultrasonic Sensor | 1 | Proximity/intrusion distance |
| PIR Motion Sensor | 1 | Human/motion detection |
| IR Obstacle Sensor | 1 | Close obstacle detection |
| MQ-2/MQ-135 Gas Sensor | 1 | Gas/smoke detection (analog) |
| Active Buzzer | 1 | Local alarm |
| Jumper wires, breadboard | - | Prototyping |

## Pin Connections (ESP32)

| Sensor/Module | Pin | ESP32 GPIO |
|---|---|---|
| HC-SR04 Trig | Trig | GPIO 18 |
| HC-SR04 Echo | Echo | GPIO 19 |
| PIR | OUT | GPIO 2 |
| IR Sensor | OUT | GPIO 13 |
| Gas Sensor | AO | GPIO 34 |
| Buzzer | + | GPIO 23 |
| All modules | GND | GND |

## How It Works

1. ESP32 connects to WiFi and initializes Telegram bot.
2. Sensors are polled in a loop.
3. If any condition is triggered (close object, motion, IR detection, gas above threshold), a Telegram message is sent.
4. A cooldown prevents alert spam.
5. Buzzer provides immediate local feedback.

## Setup

1. Install libraries: `UniversalTelegramBot`, `ArduinoJson` (and ESP32 board support).
2. Create a Telegram bot via BotFather and get `botToken`.
3. Get your chat/group `chatID`.
4. Update WiFi and Telegram credentials in the sketch.
5. Calibrate gas threshold for your environment.
6. Upload `shop_security_telegram.ino`.

## Security Notes

- Do not hardcode real credentials in public repos; use secrets or a separate config header.
- `client.setInsecure()` skips certificate validation; acceptable for demos but not production.
- Add proper power regulation for sensors, especially gas modules.

## Future Improvements

- Add Firebase/InfluxDB logging.
- Add OLED/LCD local dashboard.
- Add battery backup and tamper detection.
- Use interrupts or RTOS tasks for cleaner sensor handling.

---
**Author:** Swadhin Biswas  
**Email:** swadhinbiswas.cse@gmail.com  
**GitHub:** [swadhinbiswas](https://github.com/swadhinbiswas)
