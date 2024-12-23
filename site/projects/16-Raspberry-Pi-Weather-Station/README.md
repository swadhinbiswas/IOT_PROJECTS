# 16 - Raspberry Pi Weather Station

[← Back to portfolio](../../README.md) · [Wiring diagram](diagram.svg) · [Watch 11s walkthrough](../../videos/16-Raspberry-Pi-Weather-Station.mp4)


Log temperature, humidity, pressure and altitude to CSV and expose a local Flask dashboard.

![Animated Circuit Diagram](diagram.svg)

## Overview

This Raspberry Pi project uses Python and standard Linux tooling. Diagrams use real component artwork; code and requirements are included so you can reproduce the build.

## Components

| Component | Qty | Purpose |
|---|---:|---|
| Raspberry Pi 3/4 | 1 | Controller + logger |
| DHT11 Sensor | 1 | Temperature/humidity |
| BMP180 Sensor | 1 | Pressure/altitude |
| Jumper wires | - | I2C + GPIO connections |

## Pin Connections (40-pin header)

| Module / Pin | Pi Pin | Notes |
|---|---|---|
| DHT11 DATA | GPIO17 (pin 11) | Digital data |
| BMP180 SDA | GPIO2 / SDA (pin 3) | I2C data |
| BMP180 SCL | GPIO3 / SCL (pin 5) | I2C clock |
| VCC | 3V3 / 5V | Per sensor |
| GND | GND | Common ground |

## Setup

1. Enable I2C via raspi-config.
2. Wire DHT11 to GPIO17 and BMP180 to I2C.
3. Install requirements: pip3 install -r requirements.txt
4. Run python3 weather_logger.py and open http://<pi-ip>:5000

## Running

```bash
python3 app.py
```

Open the displayed URL from another device on the same network.

## Historical Charts

Every reading is appended to `~/weather_log.csv`. The `/history` page plots the last 200 samples with Chart.js (temperature, humidity and pressure) and shows a latest-readings table.

![Weather history preview](history-preview.svg)

| Route | Purpose |
|---|---|
| `/` | Live readings (logs one new sample per visit) |
| `/history` | Interactive historical charts |
| `/api/hhistory` | Same history as JSON |
| `/health` | Service status and sample count |

Set `WEATHER_LOG` to change the CSV path and `WEATHER_HISTORY` to change the chart window (default 200).

## Files
- `weather_logger.py` - sensor read, CSV logging, Flask UI, historical charts
- `requirements.txt` - Python dependencies
- CSV log path: `~/weather_log.csv`

---
**Author:** Swadhin Biswas  
**Email:** swadhinbiswas.cse@gmail.com  
**GitHub:** [swadhinbiswas](https://github.com/swadhinbiswas)
