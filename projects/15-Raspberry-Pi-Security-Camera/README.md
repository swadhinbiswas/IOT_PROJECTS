# 15 - Raspberry Pi Security Camera

[← Back to portfolio](../../README.md) · [Wiring diagram](diagram.svg) · [Watch 11s walkthrough](../../videos/15-Raspberry-Pi-Security-Camera.mp4)


Use a PIR motion sensor and Raspberry Pi camera module to record timestamped snapshots.

![Animated Circuit Diagram](diagram.svg)

## Overview

This Raspberry Pi project uses Python and standard Linux tooling. Diagrams use real component artwork; code and requirements are included so you can reproduce the build.

## Components

| Component | Qty | Purpose |
|---|---:|---|
| Raspberry Pi 3/4 | 1 | Controller |
| Raspberry Pi Camera Module | 1 | Image capture |
| PIR Motion Sensor | 1 | Motion trigger |
| Ribbon cable + jumper wires | - | Connections |

## Pin Connections (40-pin header)

| Module / Pin | Pi Pin | Notes |
|---|---|---|
| PIR OUT | GPIO17 (pin 11) | Motion input |
| PIR VCC | 5V (pin 2) | Regulated |
| PIR GND | GND (pin 6) | Common ground |
| Camera | CSI port | Enable camera in raspi-config |

## Setup

1. Enable the camera interface: sudo raspi-config -> Interface Options -> Camera.
2. Connect PIR sensor to GPIO17.
3. Install requirements: pip3 install -r requirements.txt
4. Run: python3 security_camera.py; snapshots are saved to ~/security_captures

## Running

```bash
python3 app.py
```

Open the displayed URL from another device on the same network.

## Files
- `security_camera.py` - motion loop and snapshot capture
- `requirements.txt` - Python dependencies

Add Telegram/email upload by sending the saved JPG with your preferred API.

---
**Author:** Swadhin Biswas  
**Email:** swadhinbiswas.cse@gmail.com  
**GitHub:** [swadhinbiswas](https://github.com/swadhinbiswas)
