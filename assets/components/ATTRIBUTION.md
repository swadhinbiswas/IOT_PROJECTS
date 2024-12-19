# Component Artwork & Attribution

The animated circuit diagrams in this repository embed **real component SVG artwork** sourced from the open-source Fritzing parts library.

- Sources:
  - [fritzing/fritzing-parts](https://github.com/fritzing/fritzing-parts) (develop branch) - sensors, LCD, relay, servo, Raspberry Pi, Arduino Uno and other parts
  - [wokwi/wokwi-boards](https://github.com/wokwi/wokwi-boards) - `esp32-devkit-v4-board.svg` (ESP32 DevKit C V4 board artwork)
- License: Fritzing parts are distributed under Creative Commons Attribution-ShareAlike / related open licenses; see the upstream repository for per-part licensing.
- Local copies: `assets/components/`

Components used include the ESP32 DevKit C V4, Arduino Uno, Raspberry Pi 4B, HC-SR04 ultrasonic sensor, DHT22, PIR motion sensor, MQ gas sensor, SG90 servo, buzzer, 16x2 LCD, BMP180, MFRC522 RFID, soil moisture sensor, relay, OLED display, LEDs, resistors, camera module, and push buttons.

Diagrams are generated SVGs with:
- light "Tinkercad/Wokwi-like" grid canvas,
- real component images placed on the board,
- colored wires with animated signal dots (SMIL animation),
- explicit pin labels and legend.

Wokwi-compatible `diagram.json` files are included in selected projects for direct simulation at [wokwi.com](https://wokwi.com/).
