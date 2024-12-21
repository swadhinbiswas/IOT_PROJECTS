# 14 - Raspberry Pi Smart Home Dashboard

[← Back to portfolio](../../README.md) · [Wiring diagram](diagram.svg)


A Flask web dashboard for DHT11 temperature/humidity with LED and buzzer control via GPIO.

![Animated Circuit Diagram](diagram.svg)

## Overview

This Raspberry Pi project uses Python and standard Linux tooling. Diagrams use real component artwork; code and requirements are included so you can reproduce the build.

## Components

| Component | Qty | Purpose |
|---|---:|---|
| Raspberry Pi 3/4 | 1 | Controller + web server |
| DHT11 Sensor | 1 | Temperature/humidity |
| LED + 220Ω | 1 | Controlled output |
| Active buzzer | 1 | Test alarm |
| Jumper wires | - | Connections |

## Pin Connections (40-pin header)

| Module / Pin | Pi Pin | Notes |
|---|---|---|
| DHT11 DATA | GPIO17 (pin 11) | 4k7 pull-up if bare sensor |
| LED anode | GPIO18 (pin 12) | Via 220Ω resistor |
| Buzzer + | GPIO27 (pin 13) | Active buzzer |
| All VCC | 5V / 3V3 | Per module |
| All GND | GND | Common ground |

## Setup

1. Enable I2C/SPI only if needed; install python3-pip and requirements.
2. Wire DHT11, LED and buzzer to the 40-pin header.
3. Run: pip3 install -r requirements.txt
4. Run: python3 app.py and open http://<pi-ip>:5000

## Running

```bash
python3 app.py
```

Open the displayed URL from another device on the same network.

## Files
- `app.py` - Flask web server and GPIO logic
- `requirements.txt` - Python dependencies

---
**Author:** Swadhin Biswas  
**Email:** swadhinbiswas.cse@gmail.com  
**GitHub:** [swadhinbiswas](https://github.com/swadhinbiswas)
