# 02 - Ultrasonic Distance Web Monitor

[← Back to portfolio](../../README.md) · [Wiring diagram](diagram.svg) · [Watch 11s walkthrough](../../videos/02-Ultrasonic-Distance-Web-Monitor.mp4) · [Wokwi simulation](diagram.json)


An ESP32 project that measures distance using an HC-SR04 ultrasonic sensor, triggers a buzzer on close-range detection, and serves a live status page over WiFi.

![Circuit Diagram](diagram.svg)

## Overview

This project turns an ESP32 into a simple distance-monitoring station. It is useful for proximity alerts, obstacle detection demos, and as a starting point for parking/level-monitoring systems.

## Components

| Component | Qty | Purpose |
|---|---:|---|
| ESP32 Dev Board | 1 | Microcontroller + WiFi web server |
| HC-SR04 Ultrasonic Sensor | 1 | Distance measurement |
| Active buzzer | 1 | Local proximity alert |
| Jumper wires | - | Connections |
| Breadboard | 1 | Prototyping |

## Pin Connections

| HC-SR04 Pin | ESP32 Pin |
|---|---|
| VCC | 5V / VIN |
| Trig | GPIO 2 |
| Echo | GPIO 4 (use voltage divider if needed) |
| GND | GND |

| Buzzer Pin | ESP32 Pin |
|---|---|
| + | GPIO 5 |
| - | GND |

> **Note:** HC-SR04 Echo is 5V. Use a voltage divider or level shifter to protect ESP32 GPIO.

## How It Works

1. ESP32 connects to WiFi and starts an HTTP server on port 80.
2. It triggers the HC-SR04 and measures echo pulse duration.
3. Distance is calculated as `duration * 0.034 / 2`.
4. If an object is within 20 cm, the buzzer turns ON.
5. Any browser on the same network can view the live status page.

## Setup

1. Install ESP32 board support in Arduino IDE.
2. Update `ssid` and `password`.
3. Upload `ultrasonic_web_monitor.ino`.
4. Open Serial Monitor at 115200 baud to get the ESP32 IP.
5. Visit `http://<ESP32-IP>/` in a browser.

## API / UI

The root page returns an auto-refreshing HTML dashboard showing current distance and alert state.

## Future Improvements

- Add JSON endpoint (`/api/distance`) for integrations.
- Log distance history to SPIFFS or cloud.
- Add adjustable threshold via web form.
- Replace buzzer with relay/notification service.

---
**Author:** Swadhin Biswas  
**Email:** swadhinbiswas.cse@gmail.com  
**GitHub:** [swadhinbiswas](https://github.com/swadhinbiswas)
