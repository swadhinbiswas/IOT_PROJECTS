# 14 - Raspberry Pi Smart Home Dashboard

[← Back to portfolio](../../README.md) · [Wiring diagram](diagram.svg) · [Watch 11s walkthrough](../../videos/14-Raspberry-Pi-Smart-Home-Dashboard.mp4)


A Flask web dashboard for DHT11 temperature/humidity with LED and buzzer control via GPIO, plus **MQTT publishing and automatic Home Assistant discovery**.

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

## MQTT & Home Assistant

The app publishes sensor data and device state to an MQTT broker and announces **four entities** through Home Assistant MQTT discovery, so they appear automatically in Home Assistant with no YAML required.

### Broker setup

```bash
sudo apt install mosquitto mosquitto-clients
pip3 install -r requirements.txt
MQTT_BROKER=localhost python3 app.py
```

In Home Assistant, enable the **MQTT integration** pointing to the same broker. The discovery prefix defaults to `homeassistant`.

### Configuration (environment variables)

| Variable | Default | Purpose |
|---|---|---|
| `MQTT_BROKER` | `localhost` | Broker hostname/IP |
| `MQTT_PORT` | `1883` | Broker port |
| `MQTT_USER` / `MQTT_PASS` | unset | Optional broker credentials |
| `MQTT_PREFIX` | `home/iot/smarthome` | Topic root for state/commands |
| `HA_DISCOVERY_PREFIX` | `homeassistant` | Home Assistant discovery root |
| `HA_ENABLED` | `1` | Set `0` to disable discovery |

### Topics

| Topic | Direction | Payload |
|---|---|---|
| `home/iot/smarthome/state` | publish | JSON with temperature, humidity, LED, buzzer, timestamp |
| `home/iot/smarthome/temperature` | publish | Temperature in °C |
| `home/iot/smarthome/humidity` | publish | Relative humidity % |
| `home/iot/smarthome/led/state` | publish (retained) | `ON` / `OFF` |
| `home/iot/smarthome/led/set` | subscribe | `ON`, `OFF`, `TOGGLE` |
| `home/iot/smarthome/buzzer/state` | publish (retained) | `ON` / `OFF` |
| `home/iot/smarthome/buzzer/set` | subscribe | `ON`, `OFF`, `TOGGLE`, `ALARM` |

### Verification

```bash
mosquitto_sub -h localhost -t 'home/iot/smarthome/#' -v
mosquitto_pub -h localhost -t 'home/iot/smarthome/led/set' -m TOGGLE
curl http://localhost:5000/api/state
```

If the broker is offline, the web UI keeps working and the MQTT thread retries every 5 seconds.

## Files
- `app.py` - Flask web server, GPIO logic, MQTT client, Home Assistant discovery
- `requirements.txt` - Python dependencies (including `paho-mqtt`)

---
**Author:** Swadhin Biswas  
**Email:** swadhinbiswas.cse@gmail.com  
**GitHub:** [swadhinbiswas](https://github.com/swadhinbiswas)
