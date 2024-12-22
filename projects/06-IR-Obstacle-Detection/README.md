# 06 - IR Obstacle Detection System

[← Back to portfolio](../../README.md) · [Wiring diagram](diagram.svg) · [Watch 11s walkthrough](../../videos/06-IR-Obstacle-Detection.mp4)


An IR sensor-based obstacle detection module that triggers buzzer and LED when an object is detected. Useful for proximity sensing, line/edge prototypes, and entry alerts.

![Circuit Diagram](diagram.svg)

## Overview

IR obstacle sensors detect nearby objects by reflecting infrared light. This project reads the sensor's digital output and activates local indicators.

## Components

| Component | Qty | Purpose |
|---|---:|---|
| ESP32 / Arduino | 1 | Controller |
| IR Obstacle Sensor | 1 | Object detection |
| Buzzer | 1 | Alert |
| LED + 220Ω resistor | 1 | Visual indicator |
| Jumper wires | - | Connections |

## Pin Connections

| Module | Pin | MCU Pin (example) |
|---|---|---|
| IR Sensor | OUT | GPIO 13 |
| IR Sensor | VCC | 3.3V/5V |
| IR Sensor | GND | GND |
| Buzzer | + | GPIO 23 |
| LED | Anode | GPIO 2 |

## Notes

- Some IR modules are active LOW on detection. Check your module and invert the logic if needed.
- Adjust the onboard potentiometer for detection range.

## Setup

1. Wire the sensor and indicators.
2. Upload `ir_obstacle_detection.ino`.
3. Test detection distance and tune potentiometer.

---
**Author:** Swadhin Biswas  
**Email:** swadhinbiswas.cse@gmail.com  
**GitHub:** [swadhinbiswas](https://github.com/swadhinbiswas)
