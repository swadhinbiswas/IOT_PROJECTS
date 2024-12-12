# IoT Projects Portfolio

A collection of **10 practical Internet of Things (IoT) projects** built around ESP32/Arduino, sensors, actuators, and real-world alert/monitoring use cases. This repository started as a shop-security prototype and evolved into a structured IoT learning portfolio with circuit diagrams, documented wiring, and runnable sketches.

![Portfolio Overview](assets/images/portfolio-overview.svg)

## Highlights

- **10 end-to-end projects** - from simple sensor alarms to WiFi/Telegram-connected systems
- **Circuit diagrams** - each project includes an SVG block/circuit diagram
- **Documented wiring** - pin maps, components, setup steps, and improvement ideas
- **Real IoT patterns** - local alarms, web dashboards, cloud messaging, access control

## Project Catalog

| # | Project | Source | Diagram |
|---:|---|---|---|
| 1 | [RFID Access Control with LCD](projects/01-RFID-Access-Control/) | `projects/01-RFID-Access-Control/rfid_access_control.ino` | [Diagram](projects/01-RFID-Access-Control/diagram.svg) |
| 2 | [Ultrasonic Distance Web Monitor](projects/02-Ultrasonic-Distance-Web-Monitor/) | `projects/02-Ultrasonic-Distance-Web-Monitor/ultrasonic_web_monitor.ino` | [Diagram](projects/02-Ultrasonic-Distance-Web-Monitor/diagram.svg) |
| 3 | [Smart Shop Security System with Telegram Alerts](projects/03-Smart-Shop-Security-Telegram/) | `projects/03-Smart-Shop-Security-Telegram/shop_security_telegram.ino` | [Diagram](projects/03-Smart-Shop-Security-Telegram/diagram.svg) |
| 4 | [Gas Leak Detection System](projects/04-Gas-Leak-Detection-System/) | `projects/04-Gas-Leak-Detection-System/gas_leak_detection.ino` | [Diagram](projects/04-Gas-Leak-Detection-System/diagram.svg) |
| 5 | [PIR Motion Alarm System](projects/05-PIR-Motion-Alarm-System/) | `projects/05-PIR-Motion-Alarm-System/pir_motion_alarm.ino` | [Diagram](projects/05-PIR-Motion-Alarm-System/diagram.svg) |
| 6 | [IR Obstacle Detection System](projects/06-IR-Obstacle-Detection/) | `projects/06-IR-Obstacle-Detection/ir_obstacle_detection.ino` | [Diagram](projects/06-IR-Obstacle-Detection/diagram.svg) |
| 7 | [Smart Temperature & Humidity Monitor](projects/07-Smart-Temperature-Humidity-Monitor/) | `projects/07-Smart-Temperature-Humidity-Monitor/temp_humidity_monitor.ino` | [Diagram](projects/07-Smart-Temperature-Humidity-Monitor/diagram.svg) |
| 8 | [IoT Weather Station](projects/08-IoT-Weather-Station/) | `projects/08-IoT-Weather-Station/weather_station.ino` | [Diagram](projects/08-IoT-Weather-Station/diagram.svg) |
| 9 | [Smart Door Lock System](projects/09-Smart-Door-Lock/) | `projects/09-Smart-Door-Lock/smart_door_lock.ino` | [Diagram](projects/09-Smart-Door-Lock/diagram.svg) |
| 10 | [Ultrasonic Parking Assistant](projects/10-Ultrasonic-Parking-Assistant/) | `projects/10-Ultrasonic-Parking-Assistant/parking_assistant.ino` | [Diagram](projects/10-Ultrasonic-Parking-Assistant/diagram.svg) |

## Repository Structure

```text
IOT_PROJECTS/
├── README.md
├── assets/
│   └── images/
│       └── portfolio-overview.svg
├── projects/
│   ├── 01-RFID-Access-Control/
│   ├── 02-Ultrasonic-Distance-Web-Monitor/
│   ├── 03-Smart-Shop-Security-Telegram/
│   ├── 04-Gas-Leak-Detection-System/
│   ├── 05-PIR-Motion-Alarm-System/
│   ├── 06-IR-Obstacle-Detection/
│   ├── 07-Smart-Temperature-Humidity-Monitor/
│   ├── 08-IoT-Weather-Station/
│   ├── 09-Smart-Door-Lock/
│   └── 10-Ultrasonic-Parking-Assistant/
└── archive/
    └── original-code/
```

Each project folder contains:
- `*.ino` - Arduino/ESP32 sketch
- `README.md` - project documentation
- `diagram.svg` - circuit/block diagram

## Tech Stack & Hardware

- **Boards:** ESP32, ESP8266, Arduino Uno/Nano (project-dependent)
- **Sensors:** MFRC522 RFID, HC-SR04 Ultrasonic, PIR, IR, MQ Gas, DHT11/DHT22, BMP180
- **Actuators/UI:** Buzzer, LEDs, Servo, 16x2 I2C LCD
- **Connectivity:** WiFi, HTTP Web Server, Telegram Bot API
- **Tools:** Arduino IDE / PlatformIO, Git, GitHub

## Getting Started

1. **Clone the repo**
   ```bash
   git clone git@github.com:swadhinbiswas/IOT_PROJECTS.git
   cd IOT_PROJECTS
   ```
2. **Open a project** in Arduino IDE or PlatformIO (e.g. `projects/01-RFID-Access-Control/`).
3. **Install required libraries** listed in that project's README.
4. **Update credentials/pins** (`WIFI_SSID`, `BOT_TOKEN`, sensor pins, etc.).
5. **Wire components** following the project diagram and pin table.
6. **Upload** to your board and monitor via Serial.

## Safety & Best Practices

- **Never commit real secrets** (WiFi passwords, bot tokens, API keys). Use placeholders or a local config file.
- **Check voltage levels** - ESP32 GPIOs are 3.3V; use level shifting/dividers where needed (e.g., HC-SR04 Echo).
- **Gas sensors are prototypes** - do not use MQ-based projects as certified safety devices.
- **Use proper power** for servos/relays; avoid drawing motor current from MCU pins.

## Project Diagram Style

Diagrams are included as SVG files so they render directly on GitHub and remain easy to version-control. Each diagram shows the controller, key modules, signal flow, and alert/output paths.

## Author

**Swadhin Biswas**  
- GitHub: [@swadhinbiswas](https://github.com/swadhinbiswas)  
- Email: swadhinbiswas.cse@gmail.com

## License

This repository is shared for learning and portfolio purposes. Feel free to fork and adapt with attribution.
