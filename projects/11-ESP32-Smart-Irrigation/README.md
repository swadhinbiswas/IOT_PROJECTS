# 11 - ESP32 Smart Irrigation System

[← Back to portfolio](../../README.md) · [Wiring diagram](diagram.svg) · [Wokwi simulation](diagram.json)


Automate plant watering with a soil moisture sensor, relay-controlled pump, and ThingSpeak telemetry.

![Animated Circuit Diagram](diagram.svg)

## Overview

ESP32 Smart Irrigation System is a complete, beginner-friendly IoT build with documented wiring, runnable source code and safety notes. All credentials in the sketch are placeholders - replace them locally before deploying.

## Components

| Component | Qty | Purpose |
|---|---:|---|
| ESP32 DevKit V1 | 1 | Controller + WiFi |
| Soil Moisture Sensor | 1 | Analog soil moisture |
| Relay Module (1-channel) | 1 | Pump control |
| Water pump + tubing | 1 | Watering actuator |
| LED + 220Ω | 1 | Pump status |
| External 5V supply | 1 | Relay/pump power |

## Pin Connections

| Module / Pin | Board Pin | Notes |
|---|---|---|
| Soil AO | GPIO34 | Analog input |
| Relay IN | GPIO26 | Active-low control |
| LED (via resistor) | GPIO2 | Pump on indicator |
| Soil VCC | 3.3V/5V | Per sensor spec |
| Relay VCC | 5V | External supply |
| All GND | GND | Common ground |

## How It Works

1. The board reads sensors / user input.
2. Logic in the sketch decides whether a threshold or event occurred.
3. Actuators, a local display, or a cloud service provide feedback.
4. Serial output helps debugging and calibration.

## Setup

1. Install ESP32 board support and libraries (WiFi, HTTPClient are built-in).
2. Calibrate dryThreshold by reading dry and wet soil values in Serial Monitor.
3. Wire relay inputs carefully; mains/water pumps can be dangerous.
4. Set WiFi and ThingSpeak write key.
5. Upload and observe moisture and pump state.

## Code Notes

Relay modules are commonly active-low: `LOW` energizes the pump. The sketch enforces a maximum pump runtime to avoid flooding if the sensor fails.

## Wokwi Simulation
A ready [diagram.json](diagram.json) is included for Wokwi (simulates soil value with a potentiometer).

---
**Author:** Swadhin Biswas  
**Email:** swadhinbiswas.cse@gmail.com  
**GitHub:** [swadhinbiswas](https://github.com/swadhinbiswas)
