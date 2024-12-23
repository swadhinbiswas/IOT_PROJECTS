# 13 - ESP32-CAM Motion Alert Node

[← Back to portfolio](../../README.md) · [Wiring diagram](diagram.svg) · [Watch 11s walkthrough](../../videos/13-ESP32-CAM-Motion-Alert.mp4)


A motion-triggered security camera node concept using ESP32-CAM, PIR sensor and Telegram alerts.

![Animated Circuit Diagram](diagram.svg)

## Overview

ESP32-CAM Motion Alert Node is a complete, beginner-friendly IoT build with documented wiring, runnable source code and safety notes. All credentials in the sketch are placeholders - replace them locally before deploying.

## Components

| Component | Qty | Purpose |
|---|---:|---|
| ESP32-CAM module | 1 | Camera + WiFi |
| PIR Motion Sensor (HC-SR501) | 1 | Motion trigger |
| FTDI USB-TTL adapter | 1 | Programming |
| External 5V 2A supply | 1 | Stable camera power |
| Jumper wires | - | Connections |

## Pin Connections

| Module / Pin | Board Pin | Notes |
|---|---|---|
| PIR OUT | GPIO13 | Motion input |
| Flash LED | GPIO4 | Onboard/attached flash |
| PIR VCC | 5V | Regulated |
| PIR GND | GND | Common ground |
| Camera 5V | 5V | Do not power from FTDI |

## How It Works

1. The board reads sensors / user input.
2. Logic in the sketch decides whether a threshold or event occurred.
3. Actuators, a local display, or a cloud service provide feedback.
4. Serial output helps debugging and calibration.

## Setup

1. Install ESP32 board support and UniversalTelegramBot library.
2. Select the AI Thinker ESP32-CAM board and use an FTDI adapter to upload.
3. Power the camera from a stable external 5V supply.
4. Update WiFi and Telegram credentials.
5. Extend the sketch with esp32-camera capture + sendPhoto for real images.

## Code Notes

The included sketch shows the alert flow. Real image capture depends on the `esp32-camera` driver and board pin mapping; add `bot.sendPhoto()` after capturing a frame.



---
**Author:** Swadhin Biswas  
**Email:** swadhinbiswas.cse@gmail.com  
**GitHub:** [swadhinbiswas](https://github.com/swadhinbiswas)
