# 07 - Smart Temperature & Humidity Monitor

[← Back to portfolio](../../README.md) · [Wiring diagram](diagram.svg) · [Watch 11s walkthrough](../../videos/07-Smart-Temperature-Humidity-Monitor.mp4) · [Wokwi simulation](diagram.json)


An ESP32 + DHT11/DHT22 environment monitor that serves temperature and humidity readings on a local web page.

![Circuit Diagram](diagram.svg)

## Overview

This project reads ambient temperature and humidity and exposes them through a simple auto-refreshing web dashboard. It is a base for home automation, greenhouse monitoring, and data logging.

## Components

| Component | Qty | Purpose |
|---|---:|---|
| ESP32 Dev Board | 1 | WiFi + web server |
| DHT11 or DHT22 Sensor | 1 | Temperature & humidity |
| 10kΩ resistor (if module needed) | 1 | Pull-up for data line |
| Jumper wires | - | Connections |

## Pin Connections

| DHT Pin | ESP32 |
|---|---|
| VCC | 3.3V |
| DATA | GPIO 4 |
| GND | GND |

## Setup

1. Install ESP32 board support and `DHT sensor library` by Adafruit (+ Adafruit Unified Sensor).
2. Set WiFi credentials.
3. Select `DHT11` or `DHT22` in `DHTTYPE`.
4. Upload and open the IP printed on Serial Monitor.

## Future Improvements

- Add MQTT/Home Assistant integration.
- Log data to InfluxDB/Google Sheets.
- Add alerts for high temperature/humidity.

---
**Author:** Swadhin Biswas  
**Email:** swadhinbiswas.cse@gmail.com  
**GitHub:** [swadhinbiswas](https://github.com/swadhinbiswas)
