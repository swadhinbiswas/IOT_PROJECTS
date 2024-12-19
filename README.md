# IoT Projects Portfolio - ESP32, ESP8266 & Raspberry Pi

A **16-project IoT portfolio** built with ESP32/ESP8266 microcontrollers and Raspberry Pi single-board computers. It covers access control, security, environmental monitoring, irrigation, air quality, smart home dashboards, camera systems and weather logging - with runnable code, real component diagrams, and Wokwi simulation files.

![Portfolio Overview](assets/images/portfolio-overview.svg)

## Highlights

- **16 complete projects** - 13 microcontroller builds + 3 Raspberry Pi Python builds
- **Real component artwork** - diagrams embed open-source Fritzing SVG parts and the Wokwi ESP32 DevKit C V4 board (Raspberry Pi 4B, Arduino Uno, sensors, actuators)
- **Animated signal flow** - moving dots on wires show power, data, I2C, analog readings and alerts
- **Wokwi-ready** - selected ESP32 projects include `diagram.json` for simulation
- **Proper documentation** - per-project components, pin tables, setup steps, code notes and safety guidance

## Project Catalog

| # | Project | Main code | Wokwi | Diagram |
|---:|---|---|:---:|---|
| 1 | [01 - RFID Access Control with LCD](projects/01-RFID-Access-Control/README.md) | `rfid_access_control.ino` | — | [SVG](projects/01-RFID-Access-Control/diagram.svg) |
| 2 | [02 - Ultrasonic Distance Web Monitor](projects/02-Ultrasonic-Distance-Web-Monitor/README.md) | `ultrasonic_web_monitor.ino` | Yes | [SVG](projects/02-Ultrasonic-Distance-Web-Monitor/diagram.svg) |
| 3 | [03 - Smart Shop Security System with Telegram Alerts](projects/03-Smart-Shop-Security-Telegram/README.md) | `shop_security_telegram.ino` | Yes | [SVG](projects/03-Smart-Shop-Security-Telegram/diagram.svg) |
| 4 | [04 - Gas Leak Detection System](projects/04-Gas-Leak-Detection-System/README.md) | `gas_leak_detection.ino` | — | [SVG](projects/04-Gas-Leak-Detection-System/diagram.svg) |
| 5 | [05 - PIR Motion Alarm System](projects/05-PIR-Motion-Alarm-System/README.md) | `pir_motion_alarm.ino` | Yes | [SVG](projects/05-PIR-Motion-Alarm-System/diagram.svg) |
| 6 | [06 - IR Obstacle Detection System](projects/06-IR-Obstacle-Detection/README.md) | `ir_obstacle_detection.ino` | — | [SVG](projects/06-IR-Obstacle-Detection/diagram.svg) |
| 7 | [07 - Smart Temperature & Humidity Monitor](projects/07-Smart-Temperature-Humidity-Monitor/README.md) | `temp_humidity_monitor.ino` | Yes | [SVG](projects/07-Smart-Temperature-Humidity-Monitor/diagram.svg) |
| 8 | [08 - IoT Weather Station](projects/08-IoT-Weather-Station/README.md) | `weather_station.ino` | — | [SVG](projects/08-IoT-Weather-Station/diagram.svg) |
| 9 | [09 - Smart Door Lock System](projects/09-Smart-Door-Lock/README.md) | `smart_door_lock.ino` | — | [SVG](projects/09-Smart-Door-Lock/diagram.svg) |
| 10 | [10 - Ultrasonic Parking Assistant](projects/10-Ultrasonic-Parking-Assistant/README.md) | `parking_assistant.ino` | — | [SVG](projects/10-Ultrasonic-Parking-Assistant/diagram.svg) |
| 11 | [11 - ESP32 Smart Irrigation System](projects/11-ESP32-Smart-Irrigation/README.md) | `smart_irrigation.ino` | Yes | [SVG](projects/11-ESP32-Smart-Irrigation/diagram.svg) |
| 12 | [12 - ESP32 Air Quality Monitor](projects/12-ESP32-Air-Quality-Monitor/README.md) | `air_quality_monitor.ino` | Yes | [SVG](projects/12-ESP32-Air-Quality-Monitor/diagram.svg) |
| 13 | [13 - ESP32-CAM Motion Alert Node](projects/13-ESP32-CAM-Motion-Alert/README.md) | `esp32cam_motion_alert.ino` | — | [SVG](projects/13-ESP32-CAM-Motion-Alert/diagram.svg) |
| 14 | [14 - Raspberry Pi Smart Home Dashboard](projects/14-Raspberry-Pi-Smart-Home-Dashboard/README.md) | `app.py` | — | [SVG](projects/14-Raspberry-Pi-Smart-Home-Dashboard/diagram.svg) |
| 15 | [15 - Raspberry Pi Security Camera](projects/15-Raspberry-Pi-Security-Camera/README.md) | `security_camera.py` | — | [SVG](projects/15-Raspberry-Pi-Security-Camera/diagram.svg) |
| 16 | [16 - Raspberry Pi Weather Station](projects/16-Raspberry-Pi-Weather-Station/README.md) | `weather_logger.py` | — | [SVG](projects/16-Raspberry-Pi-Weather-Station/diagram.svg) |

## Repository Structure

```text
IOT_PROJECTS/
├── README.md
├── assets/
│   ├── images/
│   │   └── portfolio-overview.svg
│   └── components/           # real Fritzing SVG component artwork
│       ├── ATTRIBUTION.md
│       └── *.svg
├── projects/
│   ├── 01-RFID-Access-Control/
│   ├── 02-Ultrasonic-Distance-Web-Monitor/
│   ├── 03-Smart-Shop-Security-Telegram/
│   ├── ...
│   └── 16-Raspberry-Pi-Weather-Station/
└── archive/original-code/    # original sketches that started this repo
```

Each project folder contains:
- source code (`.ino` for Arduino/ESP, `.py` for Raspberry Pi),
- `README.md` with wiring and setup,
- `diagram.svg` - animated wiring diagram with real component artwork,
- selected projects: `diagram.json` for Wokwi simulation,
- Raspberry Pi projects: `requirements.txt`.

## Diagram Style

Diagrams are generated as SVG with:
- a light grid canvas similar to Tinkercad / Wokwi,
- embedded real component SVGs from the Fritzing library,
- colored wired paths with animated dots,
- clear pin labels and footer credits.

See [Component Artwork & Attribution](assets/components/ATTRIBUTION.md).

## Getting Started

### Microcontroller projects (ESP32/ESP8266)

1. Install Arduino IDE or PlatformIO with ESP32 board support.
2. Open a project folder and install the libraries listed in its README.
3. Update placeholders such as `YOUR_WIFI_SSID`, `YOUR_BOT_TOKEN`, `authorizedUID`.
4. Wire components according to `diagram.svg` and the pin table.
5. Upload and monitor Serial output at the baud rate in the sketch.

### Raspberry Pi projects

1. Use Raspberry Pi OS with network access.
2. `pip3 install -r requirements.txt` inside the project folder.
3. Enable I2C/camera interfaces where needed (`sudo raspi-config`).
4. Run `python3 app.py` (or the file named in the project README).

### Wokwi simulation

For projects with `diagram.json`, create a Wokwi project, paste the sketch, replace the generated `diagram.json`, and press play. The Wokwi ESP32 board uses numeric pin names (e.g. `2`, `4`, `21`, `34`) matching the sketch GPIO numbers; some simulations substitute a potentiometer for a physical sensor.

## Safety & Best Practices

- Never commit real WiFi passwords, bot tokens, or API keys.
- ESP32 GPIOs are 3.3V: use level shifting for 5V sensor echoes and avoid over-voltage.
- MQ gas sensors are educational indicators, not certified safety devices.
- Relay/mains/pump projects can be dangerous: use proper insulation, fusing, and supervision.
- Power servos and cameras from adequate external supplies; share ground with the controller.

## Author

**Swadhin Biswas**
- GitHub: [@swadhinbiswas](https://github.com/swadhinbiswas)
- Email: swadhinbiswas.cse@gmail.com

## License

Shared for learning and portfolio purposes. Feel free to fork and adapt with attribution. Component artwork credits are in `assets/components/ATTRIBUTION.md`.
