# 08 - IoT Weather Station

[← Back to portfolio](../../README.md) · [Wiring diagram](diagram.svg) · [Watch 11s walkthrough](../../videos/08-IoT-Weather-Station.mp4)


A web-based weather station using ESP32, DHT11/DHT22 for temperature/humidity, and BMP180/BMP085 for pressure and altitude.

![Circuit Diagram](diagram.svg)

## Overview

This project collects basic environmental weather data and displays it on a responsive local web dashboard. It can be extended with cloud logging and historical charts.

## Components

| Component | Qty | Purpose |
|---|---:|---|
| ESP32 Dev Board | 1 | Controller + WiFi |
| DHT11/DHT22 | 1 | Temperature & humidity |
| BMP180/BMP085 | 1 | Pressure & altitude |
| Jumper wires, breadboard | - | Connections |

## Pin Connections

| Sensor | Pin | ESP32 |
|---|---|---|
| DHT | DATA | GPIO 4 |
| DHT | VCC | 3.3V |
| BMP180 | SDA | GPIO 21 |
| BMP180 | SCL | GPIO 22 |
| BMP180 | VCC | 3.3V |
| All | GND | GND |

## Setup

1. Install libraries: `DHT sensor library`, `Adafruit BMP085 Unified` / `Adafruit BMP085 Library`.
2. Configure WiFi credentials.
3. Upload `weather_station.ino`.
4. Open the ESP32 IP in a browser.

## Future Improvements

- Add rainfall/anemometer sensors.
- Push data to ThingSpeak/MQTT.
- Store readings in SD card with timestamps.

---
**Author:** Swadhin Biswas  
**Email:** swadhinbiswas.cse@gmail.com  
**GitHub:** [swadhinbiswas](https://github.com/swadhinbiswas)
