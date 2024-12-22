# 10 - Ultrasonic Parking Assistant

[← Back to portfolio](../../README.md) · [Wiring diagram](diagram.svg) · [Watch 11s walkthrough](../../videos/10-Ultrasonic-Parking-Assistant.mp4)


A parking-distance assistant using HC-SR04 and three LEDs (green/yellow/red) with a buzzer for close-range warning.

![Circuit Diagram](diagram.svg)

## Overview

This project gives intuitive distance feedback while parking or approaching an obstacle. Green means safe, yellow means caution, red+buzzer means too close.

## Components

| Component | Qty | Purpose |
|---|---:|---|
| Arduino Uno/Nano / ESP32 | 1 | Controller |
| HC-SR04 Ultrasonic Sensor | 1 | Distance measurement |
| Green LED + resistor | 1 | Safe zone |
| Yellow LED + resistor | 1 | Caution zone |
| Red LED + resistor | 1 | Danger zone |
| Buzzer | 1 | Close-range alert |
| Jumper wires, breadboard | - | Connections |

## Pin Connections (Arduino example)

| Module | Pin | Arduino |
|---|---|---|
| HC-SR04 | Trig | D9 |
| HC-SR04 | Echo | D10 |
| Green LED | - | D2 |
| Yellow LED | - | D3 |
| Red LED | - | D4 |
| Buzzer | - | D5 |

## Distance Zones

| Distance | Indicator |
|---|---|
| > 50 cm | Green |
| 20 - 50 cm | Yellow |
| <= 20 cm | Red + Buzzer |

## Setup

1. Wire the sensor and indicators.
2. Upload `parking_assistant.ino`.
3. Adjust thresholds for your vehicle/setup.

---
**Author:** Swadhin Biswas  
**Email:** swadhinbiswas.cse@gmail.com  
**GitHub:** [swadhinbiswas](https://github.com/swadhinbiswas)
