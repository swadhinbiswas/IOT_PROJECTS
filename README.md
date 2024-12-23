<div align="center">

![16 projects](https://img.shields.io/badge/projects-16-0ea5e9?style=for-the-badge)
![Platforms](https://img.shields.io/badge/platforms-ESP32%20%7C%20ESP8266%20%7C%20Arduino%20%7C%20Raspberry%20Pi-2563eb?style=for-the-badge)
![Wokwi ready](https://img.shields.io/badge/Wokwi-6%20simulations-059669?style=for-the-badge)
![Maintained](https://img.shields.io/badge/maintained-yes-16a34a?style=for-the-badge)

# IoT Projects Portfolio

**Build. Wire. Automate.** — 16 practical IoT projects with ESP32, ESP8266, Arduino and Raspberry Pi.

![IoT Projects Portfolio banner](assets/images/hero-banner.svg)

</div>

A hands-on collection that grew from a single shop-security sketch into a complete learning portfolio. Every project ships with runnable source, a documented pin map, and a **real-component wiring diagram** that looks like a Tinkercad/Wokwi canvas. Six projects also include `diagram.json` files for direct simulation in [Wokwi](https://wokwi.com/).

> **At a glance:** 16 projects · 13 microcontroller builds + 3 Raspberry Pi Python builds · 24 downloaded component artworks · 6 Wokwi simulations.

---

## Contents

- [Overview](#overview)
- [Website & Cloudflare Pages](#website--cloudflare-pages)
- [Highlights](#highlights)
- [Project catalog](#project-catalog)
  - [Microcontroller projects (01–13)](#microcontroller-projects-0113)
  - [Raspberry Pi projects (14–16)](#raspberry-pi-projects-1416)
- [Video walkthroughs](#video-walkthroughs)
- [Choose your build](#choose-your-build)
- [Repository layout](#repository-layout)
- [Quick start](#quick-start)
- [Hardware & software](#hardware--software)
- [Diagram system](#diagram-system)
- [Safety first](#safety-first)
- [Troubleshooting](#troubleshooting)
- [Roadmap](#roadmap)
- [Author](#author)
- [License & credits](#license--credits)

---

## Overview

| | |
|---|---|
| **Goal** | Learn IoT by building complete, documentable systems — not isolated snippets. |
| **Boards** | ESP32 DevKit, ESP8266, Arduino Uno/Nano, Raspberry Pi 3/4, ESP32-CAM. |
| **Domains** | Access control, security alarms, gas sensing, environment monitoring, irrigation, air quality, web dashboards, camera systems. |
| **Connectivity** | WiFi HTTP servers, Telegram Bot API, ThingSpeak, local CSV logging. |
| **Learning path** | Start with a single sensor (05), add a web page (02), then combine sensors + cloud alerts (03). |
| **Origin** | The five original sketches are preserved in [`archive/original-code/`](archive/original-code/). |

---

## Website & Cloudflare Pages

A complete **world-class static site** lives in [`site/`](site/) and is ready to deploy to [Cloudflare Pages](https://pages.cloudflare.com/) with zero build step.

![IoT Projects Portfolio website](site/assets/images/hero-banner.svg)

**Features:** GSAP scroll animations, animated particle network, dark/light themes, searchable and filterable 16-project catalog, a detail modal with **Panzoom** circuit-diagram viewing, syntax-highlighted source, embedded videos, video walkthrough cards, quick-start accordions and a progress timeline.

**Deploy:** connect this repository to Cloudflare Pages, set the build output directory to `site`, leave the build command empty, and deploy. `_headers`, `_redirects`, `404.html` and PWA metadata are included. Full instructions are in [`site/README.md`](site/README.md).

**Preview locally:**

```bash
cd site && python3 -m http.server 8080
# http://localhost:8080
```

After changing assets, run `bash scripts/sync-site.sh` to refresh the site's local copies.

---

## Highlights

- **16 complete projects** with components, wiring tables, setup steps and improvement ideas.
- **Real component artwork** from the open-source [Fritzing parts library](https://github.com/fritzing/fritzing-parts) and the [Wokwi ESP32 board](https://github.com/wokwi/wokwi-boards) — not generic boxes.
- **Animated SVG diagrams** with a light grid canvas, colored wires, moving signal dots and labeled pins. They stay fully readable as static images too.
- **Wokwi simulation files** for six projects — test the logic before buying hardware.
- **Video walkthroughs** — a short 11-second visual guide for every project.
- **Modern integrations** — MQTT/Home Assistant discovery on project 14, historical Chart.js dashboards on projects 11 and 16.
- **Two platforms, one structure**: every folder follows the same README + code + diagram convention.
- **Honest documentation**: placeholders for secrets, voltage warnings, and sensor-calibration notes where they matter.

---

## Project catalog

Click a card to open its full README with pin tables, code notes and safety guidance.

### Microcontroller projects (01–13)

| Preview | Project | What it does | Source | Sim |
|---|---|---|---|:---:|
| [![01](assets/cards/01.svg)](projects/01-RFID-Access-Control/README.md) | [**01 · RFID Access Control**](projects/01-RFID-Access-Control/README.md)<br>`ESP32 · MFRC522 · LCD` | Scan a card, compare its UID and show **Welcome Home** or **Wrong identity** on a 16×2 LCD. | [`rfid_access_control.ino`](projects/01-RFID-Access-Control/rfid_access_control.ino) | — |
| [![02](assets/cards/02.svg)](projects/02-Ultrasonic-Distance-Web-Monitor/README.md) | [**02 · Ultrasonic Web Monitor**](projects/02-Ultrasonic-Distance-Web-Monitor/README.md)<br>`ESP32 · HC-SR04 · HTTP` | Measure distance, sound a buzzer under 20 cm and serve a live WiFi dashboard. | [`ultrasonic_web_monitor.ino`](projects/02-Ultrasonic-Distance-Web-Monitor/ultrasonic_web_monitor.ino) | ✅ |
| [![03](assets/cards/03.svg)](projects/03-Smart-Shop-Security-Telegram/README.md) | [**03 · Shop Security + Telegram**](projects/03-Smart-Shop-Security-Telegram/README.md)<br>`ESP32 · multi-sensor · bot` | Fuse ultrasonic, PIR, IR and gas sensors into an alarm that pushes Telegram alerts. | [`shop_security_telegram.ino`](projects/03-Smart-Shop-Security-Telegram/shop_security_telegram.ino) | ✅ |
| [![04](assets/cards/04.svg)](projects/04-Gas-Leak-Detection-System/README.md) | [**04 · Gas Leak Detection**](projects/04-Gas-Leak-Detection-System/README.md)<br>`ESP32 · MQ sensor` | Threshold-based gas/smoke alarm with buzzer, LED and remote notification. | [`gas_leak_detection.ino`](projects/04-Gas-Leak-Detection-System/gas_leak_detection.ino) | — |
| [![05](assets/cards/05.svg)](projects/05-PIR-Motion-Alarm-System/README.md) | [**05 · PIR Motion Alarm**](projects/05-PIR-Motion-Alarm-System/README.md)<br>`ESP32 · HC-SR501` | Digital motion input drives a buzzer and LED for a simple local alarm. | [`pir_motion_alarm.ino`](projects/05-PIR-Motion-Alarm-System/pir_motion_alarm.ino) | ✅ |
| [![06](assets/cards/06.svg)](projects/06-IR-Obstacle-Detection/README.md) | [**06 · IR Obstacle Detection**](projects/06-IR-Obstacle-Detection/README.md)<br>`ESP32 · IR module` | Detect nearby objects and trigger immediate buzzer/LED feedback. | [`ir_obstacle_detection.ino`](projects/06-IR-Obstacle-Detection/ir_obstacle_detection.ino) | — |
| [![07](assets/cards/07.svg)](projects/07-Smart-Temperature-Humidity-Monitor/README.md) | [**07 · Temp & Humidity Monitor**](projects/07-Smart-Temperature-Humidity-Monitor/README.md)<br>`ESP32 · DHT11/22` | Serve temperature and humidity on an auto-refreshing local web page. | [`temp_humidity_monitor.ino`](projects/07-Smart-Temperature-Humidity-Monitor/temp_humidity_monitor.ino) | ✅ |
| [![08](assets/cards/08.svg)](projects/08-IoT-Weather-Station/README.md) | [**08 · IoT Weather Station**](projects/08-IoT-Weather-Station/README.md)<br>`ESP32 · DHT22 + BMP180` | Dashboard for temperature, humidity, pressure and altitude. | [`weather_station.ino`](projects/08-IoT-Weather-Station/weather_station.ino) | — |
| [![09](assets/cards/09.svg)](projects/09-Smart-Door-Lock/README.md) | [**09 · Smart Door Lock**](projects/09-Smart-Door-Lock/README.md)<br>`Arduino · servo · RFID` | RFID authentication drives a servo lock with green/red LED + buzzer feedback. | [`smart_door_lock.ino`](projects/09-Smart-Door-Lock/smart_door_lock.ino) | — |
| [![10](assets/cards/10.svg)](projects/10-Ultrasonic-Parking-Assistant/README.md) | [**10 · Parking Assistant**](projects/10-Ultrasonic-Parking-Assistant/README.md)<br>`Arduino · HC-SR04` | Green / yellow / red distance zones plus a buzzer for close-range guidance. | [`parking_assistant.ino`](projects/10-Ultrasonic-Parking-Assistant/parking_assistant.ino) | — |
| [![11](assets/cards/11.svg)](projects/11-ESP32-Smart-Irrigation/README.md) | [**11 · Smart Irrigation**](projects/11-ESP32-Smart-Irrigation/README.md)<br>`ESP32 · relay pump` | Soil moisture controls a pump; telemetry is uploaded to ThingSpeak. | [`smart_irrigation.ino`](projects/11-ESP32-Smart-Irrigation/smart_irrigation.ino) | ✅ |
| [![12](assets/cards/12.svg)](projects/12-ESP32-Air-Quality-Monitor/README.md) | [**12 · Air Quality Monitor**](projects/12-ESP32-Air-Quality-Monitor/README.md)<br>`ESP32 · MQ-135 · OLED` | Show air-quality readings on SSD1306 OLED and a web page with a warning LED. | [`air_quality_monitor.ino`](projects/12-ESP32-Air-Quality-Monitor/air_quality_monitor.ino) | ✅ |
| [![13](assets/cards/13.svg)](projects/13-ESP32-CAM-Motion-Alert/README.md) | [**13 · ESP32-CAM Alert Node**](projects/13-ESP32-CAM-Motion-Alert/README.md)<br>`ESP32-CAM · PIR` | Motion-triggered camera event with flash and Telegram alert flow. | [`esp32cam_motion_alert.ino`](projects/13-ESP32-CAM-Motion-Alert/esp32cam_motion_alert.ino) | — |

### Raspberry Pi projects (14–16)

| Preview | Project | What it does | Source | Sim |
|---|---|---|---|:---:|
| [![14](assets/cards/14.svg)](projects/14-Raspberry-Pi-Smart-Home-Dashboard/README.md) | [**14 · Smart Home Dashboard**](projects/14-Raspberry-Pi-Smart-Home-Dashboard/README.md)<br>`Pi · Flask · DHT11` | Read DHT11 and toggle an LED/buzzer from a browser dashboard. | [`app.py`](projects/14-Raspberry-Pi-Smart-Home-Dashboard/app.py) | — |
| [![15](assets/cards/15.svg)](projects/15-Raspberry-Pi-Security-Camera/README.md) | [**15 · Security Camera**](projects/15-Raspberry-Pi-Security-Camera/README.md)<br>`Pi · PIR · camera` | PIR motion triggers timestamped snapshots from the Pi camera module. | [`security_camera.py`](projects/15-Raspberry-Pi-Security-Camera/security_camera.py) | — |
| [![16](assets/cards/16.svg)](projects/16-Raspberry-Pi-Weather-Station/README.md) | [**16 · Weather Station**](projects/16-Raspberry-Pi-Weather-Station/README.md)<br>`Pi · DHT11 + BMP180` | Log environmental data to CSV and display it on a Flask dashboard. | [`weather_logger.py`](projects/16-Raspberry-Pi-Weather-Station/weather_logger.py) | — |

---

## Video walkthroughs

Every project has a short, self-contained walkthrough video showing the title card, the real wiring diagram, what the build does and a quick-start checklist.

[Open the full video index →](videos/README.md)

Example: [Play the project 03 walkthrough](videos/03-Smart-Shop-Security-Telegram.mp4)

| Format | Details |
|---|---|
| Resolution | 960 × 540, H.264 MP4 |
| Length | ~11 seconds per project |
| Audio | None — silent, captioned slides |
| Source | Rendered from each project's `diagram.svg` and README |

---

## Choose your build

| If you want to… | Start with | Then try |
|---|---|---|
| Learn RFID and access control | 01 | 09 (add a servo lock) |
| Build a WiFi web server | 02 | 07, 08 |
| Get Telegram alerts | 03 | 04, 13 |
| Monitor the environment | 07 | 08, 12, 16 |
| Control a pump or relay safely | 11 | 09 |
| Work with Raspberry Pi + Python | 14 | 15, 16 |
| Practise without buying hardware | 02, 05, 07 | 03, 11, 12 (Wokwi ✅) |

---

## Repository layout

```text
IOT_PROJECTS/
├── README.md                       # you are here
├── assets/
│   ├── images/
│   │   ├── hero-banner.svg         # portfolio banner
│   │   └── portfolio-overview.svg  # system overview diagram
│   ├── cards/                      # 16 visual project thumbnails
│   └── components/                 # 24 real component SVGs + ATTRIBUTION.md
├── projects/
│   ├── 01-RFID-Access-Control/
│   │   ├── README.md
│   │   ├── rfid_access_control.ino
│   │   ├── diagram.svg             # animated wiring diagram
│   │   └── diagram.json            # (selected projects) Wokwi simulation
│   ├── 02-Ultrasonic-Distance-Web-Monitor/
│   ├── …
│   └── 16-Raspberry-Pi-Weather-Station/
└── archive/original-code/          # the five original sketches
```

Every project folder follows the same contract:

| File | Purpose |
|---|---|
| `README.md` | Overview, components, pin map, setup, code notes, safety. |
| `*.ino` / `*.py` | Runnable source with placeholder credentials. |
| `diagram.svg` | Animated wiring diagram with real component artwork. |
| `diagram.json` | Optional Wokwi simulation. |
| `requirements.txt` | Python dependencies for Raspberry Pi projects. |

---

## Quick start

<details>
<summary><b>ESP32 / ESP8266 / Arduino sketches</b></summary>

1. Install [Arduino IDE](https://www.arduino.cc/en/software) or PlatformIO and add ESP32 board support.
2. Open any project folder and install the libraries named in its README (for example `MFRC522`, `LiquidCrystal_I2C`, `UniversalTelegramBot`, `DHT`).
3. Replace placeholders: `YOUR_WIFI_SSID`, `YOUR_BOT_TOKEN`, `authorizedUID[]`, etc. **Never commit real secrets.**
4. Wire the circuit using the project's `diagram.svg` and pin table.
5. Upload the sketch, open Serial Monitor at the documented baud rate, and calibrate thresholds (gas, soil, distance).

</details>

<details>
<summary><b>Raspberry Pi Python projects</b></summary>

1. Start from Raspberry Pi OS with network access.
2. Inside the project folder: `pip3 install -r requirements.txt`
3. Enable required interfaces with `sudo raspi-config` (I2C for 16, camera for 15).
4. Run `python3 app.py` (or the filename in the README) and open `http://<pi-ip>:5000`.

</details>

<details>
<summary><b>Wokwi simulation (projects with a ✅ above)</b></summary>

1. Create a new project at [wokwi.com](https://wokwi.com/).
2. Paste the project's `.ino` sketch into the editor.
3. Replace the generated `diagram.json` with the repository version.
4. Press **Play**. The Wokwi ESP32 board uses numeric pin names (`2`, `4`, `21`, `34`…), matching the GPIO numbers in the sketch. Sensor placeholders (e.g. a potentiometer for soil moisture) are noted in each README.

</details>

---

## Hardware & software

| Category | Used in this portfolio |
|---|---|
| **Microcontrollers** | ESP32 DevKit C V4, ESP8266 / NodeMCU, Arduino Uno, ESP32-CAM |
| **Single-board computer** | Raspberry Pi 3 / 4 |
| **Sensors** | MFRC522 RFID, HC-SR04 ultrasonic, PIR, IR, MQ gas/air quality, DHT11/DHT22, BMP180, soil moisture |
| **Actuators & UI** | Buzzer, LEDs, SG90 servo, relay, 16×2 I2C LCD, SSD1306 OLED, camera module |
| **Connectivity** | WiFi (HTTP), Telegram Bot API, ThingSpeak, MQTT-ready structure, CSV logging |
| **Tooling** | Arduino IDE / PlatformIO, Python 3 + Flask/gpiozero, Git, Wokwi, Fritzing artwork |

---

## Diagram system

Each `diagram.svg` is a self-contained vector file with:

- a light **Tinkercad/Wokwi-style grid** canvas,
- **real component images** embedded from Fritzing and Wokwi (see [credits](assets/components/ATTRIBUTION.md)),
- **color-coded wires**: red = power, dark = ground, blue = digital, green = data, purple = I²C, orange = alerts, cyan = network,
- **animated signal dots** (SMIL) that show how data moves — the diagrams also render correctly as static images,
- explicit pin labels and author footer.

Example — the multi-sensor shop security node:

![Animated wiring diagram for project 03](projects/03-Smart-Shop-Security-Telegram/diagram.svg)

---

## Safety first

- **Secrets:** keep WiFi passwords, bot tokens and API keys out of commits. Use local config files.
- **Voltage:** ESP32 GPIOs are 3.3 V. Level-shift 5 V sensor echoes (HC-SR04) and do not exceed pin ratings.
- **Gas sensors:** MQ modules are educational trend indicators, **not** certified safety devices.
- **Mains / pumps / relays:** use proper insulation, fusing, and supervision — project 11 is a prototype.
- **Power:** servo motors and cameras need adequate external supplies; always share ground with the controller.

---

## Troubleshooting

| Symptom | Quick check |
|---|---|
| `AccessDenied` / no WiFi | Confirm the sketch uses a 2.4 GHz network and the correct SSID/password. |
| Telegram bot silent | Verify `BOT_TOKEN`, `CHAT_ID`, and that `client.setInsecure()` is acceptable for your test. |
| DHT reads `nan` | Add a pull-up resistor (bare sensor), allow warm-up, and slow the polling loop. |
| HC-SR04 always 0 cm | Check Trig/Echo wiring and add a level divider on Echo for ESP32. |
| Wokwi pins do not match | Use the numeric Wokwi ESP32 pin names, not `D2`/`D4` labels. |
| Relay/pump stays on | Confirm whether the module is active-low and test the `IN` pin logic. |

---

## Roadmap

- [x] Rebuild all diagrams with real component artwork and animated signal flow.
- [x] Add Wokwi simulation files for six projects.
- [x] Add Raspberry Pi projects with Flask dashboards and CSV logging.
- [x] Add MQTT/Home Assistant integration to project 14 (auto-discovery + command topics).
- [x] Add historical charts to projects 11 and 16 (Chart.js + JSON endpoints).
- [x] Add a short video walkthrough per project (16 × 11-second MP4 guides).
- [ ] Add MQTT control to the ESP32 irrigation project.
- [ ] Record real hardware footage for the walkthroughs.

---

## Author

**Swadhin Biswas**

- GitHub: [@swadhinbiswas](https://github.com/swadhinbiswas)
- Email: [swadhinbiswas.cse@gmail.com](mailto:swadhinbiswas.cse@gmail.com)
- Repository: [IOT_PROJECTS](https://github.com/swadhinbiswas/IOT_PROJECTS)

If a project helped you learn something, star the repository or open an issue with your build photos and improvements.

---

## License & credits

Shared for learning and portfolio purposes — fork and adapt with attribution.

Component artwork comes from the [Fritzing parts library](https://github.com/fritzing/fritzing-parts) and [Wokwi boards](https://github.com/wokwi/wokwi-boards). Full details are in [`assets/components/ATTRIBUTION.md`](assets/components/ATTRIBUTION.md).
