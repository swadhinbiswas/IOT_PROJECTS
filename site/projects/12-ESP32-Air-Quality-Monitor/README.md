# 12 - ESP32 Air Quality Monitor

[← Back to portfolio](../../README.md) · [Wiring diagram](diagram.svg) · [Watch 11s walkthrough](../../videos/12-ESP32-Air-Quality-Monitor.mp4) · [Wokwi simulation](diagram.json)


Monitor MQ-135 air quality on an OLED display and a WiFi dashboard with a local warning LED.

![Animated Circuit Diagram](diagram.svg)

## Overview

ESP32 Air Quality Monitor is a complete, beginner-friendly IoT build with documented wiring, runnable source code and safety notes. All credentials in the sketch are placeholders - replace them locally before deploying.

## Components

| Component | Qty | Purpose |
|---|---:|---|
| ESP32 DevKit V1 | 1 | Controller + WiFi |
| MQ-135 Air Quality Sensor | 1 | Analog air quality |
| SSD1306 OLED 128x64 | 1 | Local readout |
| LED + 220Ω | 1 | Poor-air warning |
| Jumper wires | - | Connections |

## Pin Connections

| Module / Pin | Board Pin | Notes |
|---|---|---|
| MQ AO | GPIO34 | Analog input |
| OLED SDA | GPIO21 | I2C data |
| OLED SCL | GPIO22 | I2C clock |
| LED (via resistor) | GPIO2 | Warning |
| MQ VCC | 5V | Warm-up required |
| All GND | GND | Common ground |

## How It Works

1. The board reads sensors / user input.
2. Logic in the sketch decides whether a threshold or event occurred.
3. Actuators, a local display, or a cloud service provide feedback.
4. Serial output helps debugging and calibration.

## Setup

1. Wire MQ-135 AO to GPIO34 and OLED to I2C pins.
2. Install Adafruit SSD1306 and Adafruit GFX libraries.
3. Set WiFi credentials and calibrate the 1500 threshold after warm-up.
4. Upload and open the IP shown in Serial Monitor.

## Code Notes

MQ sensors need burn-in time and are not precision instruments. Use the value as a relative indicator and calibrate against your environment.



---
**Author:** Swadhin Biswas  
**Email:** swadhinbiswas.cse@gmail.com  
**GitHub:** [swadhinbiswas](https://github.com/swadhinbiswas)
