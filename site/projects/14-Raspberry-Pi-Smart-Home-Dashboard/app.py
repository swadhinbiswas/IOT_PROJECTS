#!/usr/bin/env python3
"""
Raspberry Pi Smart Home Dashboard
DHT11 + LED + buzzer + Flask web UI + MQTT / Home Assistant discovery.

Environment variables (all optional):
  MQTT_BROKER          default: localhost
  MQTT_PORT            default: 1883
  MQTT_USER / MQTT_PASS optional broker credentials
  MQTT_PREFIX          default: home/iot/smarthome
  HA_DISCOVERY_PREFIX  default: homeassistant
  HA_ENABLED           default: 1  (set to 0 to disable discovery)

Author: Swadhin Biswas - github.com/swadhinbiswas
"""
import json
import os
import threading
import time
from datetime import datetime

from flask import Flask, jsonify, render_template_string, request
from gpiozero import Buzzer, LED

try:
    import Adafruit_DHT
except ImportError:  # allows importing the file on non-Pi machines for testing
    Adafruit_DHT = None

try:
    import paho.mqtt.client as mqtt
except ImportError:
    mqtt = None

# ---------------- hardware ----------------
DHT_PIN = 17
LED_PIN = 18
BUZZER_PIN = 27

led = LED(LED_PIN)
buzzer = Buzzer(BUZZER_PIN)
app = Flask(__name__)

# ---------------- MQTT configuration ----------------
BROKER = os.getenv("MQTT_BROKER", "localhost")
PORT = int(os.getenv("MQTT_PORT", "1883"))
USER = os.getenv("MQTT_USER") or None
PASSWORD = os.getenv("MQTT_PASS") or None
PREFIX = os.getenv("MQTT_PREFIX", "home/iot/smarthome").strip("/")
HA_PREFIX = os.getenv("HA_DISCOVERY_PREFIX", "homeassistant").strip("/")
HA_ENABLED = os.getenv("HA_ENABLED", "1") != "0"
CLIENT_ID = f"iot-smarthome-{os.getpid()}"

TOPIC_STATE = f"{PREFIX}/state"
TOPIC_TEMP = f"{PREFIX}/temperature"
TOPIC_HUM = f"{PREFIX}/humidity"
TOPIC_LED_STATE = f"{PREFIX}/led/state"
TOPIC_LED_SET = f"{PREFIX}/led/set"
TOPIC_BUZZ_STATE = f"{PREFIX}/buzzer/state"
TOPIC_BUZZ_SET = f"{PREFIX}/buzzer/set"

DEVICE = {
    "identifiers": ["iot-smart-home-pi"],
    "name": "Pi Smart Home",
    "model": "Raspberry Pi Smart Home Dashboard",
    "manufacturer": "Swadhin Biswas",
    "sw_version": "1.1",
}

# ---------------- web UI ----------------
TEMPLATE = """<!doctype html><html><head><meta charset='utf-8'>
<meta name='viewport' content='width=device-width,initial-scale=1'>
<meta http-equiv='refresh' content='10'><title>Pi Smart Home</title>
<style>
 body{font-family:Arial,Helvetica,sans-serif;background:#0f172a;color:#e2e8f0;text-align:center;padding:36px}
 .card{background:#1e293b;padding:26px;border-radius:18px;display:inline-block;min-width:330px;box-shadow:0 12px 30px rgba(0,0,0,.3)}
 h1{margin-top:0;font-size:22px}.v{font-size:26px;color:#38bdf8;font-weight:bold}
 button{padding:10px 18px;margin:6px;border:0;border-radius:8px;background:#2563eb;color:#fff;cursor:pointer}
 button.warn{background:#dc2626}.tag{font-size:11px;color:#94a3b8;letter-spacing:1px}
 a{color:#38bdf8;text-decoration:none}
</style></head><body><div class='card'>
<div class='tag'>RASPBERRY PI · MQTT + HOME ASSISTANT</div>
<h1>Pi Smart Home</h1>
<p>Temperature <span class='v'>{{ temp }}</span> &deg;C</p>
<p>Humidity <span class='v'>{{ hum }}</span> %</p>
<p>LED <b>{{ led_state }}</b> &nbsp;|&nbsp; Buzzer <b>{{ buzz_state }}</b></p>
<form method='post'>
 <button name='action' value='toggle'>Toggle LED</button>
 <button name='action' value='alarm' class='warn'>Test Buzzer</button>
</form>
<p class='tag'><a href='/api/state'>/api/state</a> &nbsp; MQTT: {{ mqtt_status }}</p>
</div></body></html>"""


def read_dht():
    if Adafruit_DHT is None:
        return 24.0, 45.0  # demo values when the sensor library is unavailable
    humidity, temperature = Adafruit_DHT.read_retry(
        Adafruit_DHT.DHT11, DHT_PIN, retries=2, delay_seconds=1
    )
    return (temperature or 0.0), (humidity or 0.0)


def set_led(value: str):
    value = value.upper()
    if value == "ON":
        led.on()
    elif value == "OFF":
        led.off()
    elif value == "TOGGLE":
        led.toggle()
    publish_states(read_dht())
    return "ON" if led.is_lit else "OFF"


def set_buzzer(value: str):
    value = value.upper()
    if value == "ON":
        buzzer.on()
    elif value == "OFF":
        buzzer.off()
    elif value in ("TOGGLE", "ALARM"):
        buzzer.beep(0.2, 0.2, 3, background=True)
    return "ON" if buzzer.is_active else "OFF"


# ---------------- MQTT ----------------
mqtt_client = None
mqtt_status = {"connected": False}


def publish(client, topic, payload, retain=False):
    if client is None or not client.is_connected():
        return
    try:
        client.publish(topic, payload, retain=retain, qos=0)
    except Exception as exc:  # pragma: no cover - network dependent
        print(f"MQTT publish error: {exc}")


def publish_states(sensor=None):
    temperature, humidity = sensor if sensor is not None else read_dht()
    led_state = "ON" if led.is_lit else "OFF"
    buzz_state = "ON" if buzzer.is_active else "OFF"
    payload = {
        "temperature": round(temperature, 1),
        "humidity": round(humidity, 1),
        "led": led_state,
        "buzzer": buzz_state,
        "timestamp": datetime.utcnow().isoformat() + "Z",
    }
    publish(mqtt_client, TOPIC_STATE, json.dumps(payload))
    publish(mqtt_client, TOPIC_TEMP, round(temperature, 1))
    publish(mqtt_client, TOPIC_HUM, round(humidity, 1))
    publish(mqtt_client, TOPIC_LED_STATE, led_state, retain=True)
    publish(mqtt_client, TOPIC_BUZZ_STATE, buzz_state, retain=True)


def publish_discovery(client):
    """Home Assistant MQTT discovery: entities appear automatically."""
    if not HA_ENABLED:
        return
    base = f"{HA_PREFIX}/sensor/iot-smart-home"
    def send(uid, config):
        publish(client, f"{base}/{uid}/config", json.dumps(config), retain=True)

    send("temp", {
        "name": "Smart Home Temperature", "unique_id": "iot_sh_temp",
        "state_topic": TOPIC_STATE, "value_template": "{{ value_json.temperature }}",
        "unit_of_measurement": "°C", "device_class": "temperature",
        "device": DEVICE,
    })
    send("hum", {
        "name": "Smart Home Humidity", "unique_id": "iot_sh_hum",
        "state_topic": TOPIC_STATE, "value_template": "{{ value_json.humidity }}",
        "unit_of_measurement": "%", "device_class": "humidity",
        "device": DEVICE,
    })
    for uid, name, state_topic, command_topic in (
        ("led", "Smart Home LED", TOPIC_LED_STATE, TOPIC_LED_SET),
        ("buzzer", "Smart Home Buzzer", TOPIC_BUZZ_STATE, TOPIC_BUZZ_SET),
    ):
        publish(client, f"{HA_PREFIX}/switch/iot-smart-home/{uid}/config", json.dumps({
            "name": name, "unique_id": f"iot_sh_{uid}",
            "state_topic": state_topic, "command_topic": command_topic,
            "payload_on": "ON", "payload_off": "OFF",
            "device": DEVICE,
        }), retain=True)


def on_connect(client, userdata, flags, reason_code, properties=None):
    mqtt_status["connected"] = True
    print(f"MQTT connected (rc={reason_code})")
    publish_discovery(client)
    client.subscribe([(TOPIC_LED_SET, 0), (TOPIC_BUZZ_SET, 0)])
    publish_states()


def on_disconnect(client, userdata, flags, reason_code, properties=None):
    mqtt_status["connected"] = False
    print(f"MQTT disconnected (rc={reason_code}); retrying...")


def on_message(client, userdata, msg):
    value = msg.payload.decode("utf-8", "ignore").strip()
    if msg.topic == TOPIC_LED_SET:
        publish(client, TOPIC_LED_STATE, set_led(value), retain=True)
    elif msg.topic == TOPIC_BUZZ_SET:
        publish(client, TOPIC_BUZZ_STATE, set_buzzer(value), retain=True)


def start_mqtt():
    global mqtt_client
    if mqtt is None:
        print("paho-mqtt not installed - running web UI only")
        return
    if hasattr(mqtt, "CallbackAPIVersion"):
        client = mqtt.Client(client_id=CLIENT_ID,
                             callback_api_version=mqtt.CallbackAPIVersion.VERSION2)
    else:  # paho-mqtt 1.x
        client = mqtt.Client(client_id=CLIENT_ID)
    client.on_connect = on_connect
    client.on_disconnect = on_disconnect
    client.on_message = on_message
    if USER and PASSWORD:
        client.username_pw_set(USER, PASSWORD)
    client.will_set(TOPIC_STATE, json.dumps({"online": False}), retain=True)
    mqtt_client = client

    def loop():
        while True:
            try:
                client.connect(BROKER, PORT, keepalive=60)
                client.loop_forever(retry_first_connection=True)
            except Exception as exc:  # pragma: no cover - network dependent
                mqtt_status["connected"] = False
                print(f"MQTT broker unavailable: {exc}; retry in 5s")
                time.sleep(5)

    threading.Thread(target=loop, daemon=True, name="mqtt-loop").start()


# ---------------- routes ----------------
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        action = request.form.get("action")
        if action == "toggle":
            publish(mqtt_client, TOPIC_LED_STATE, set_led("TOGGLE"), retain=True)
        elif action == "alarm":
            set_buzzer("ALARM")
    temperature, humidity = read_dht()
    publish_states((temperature, humidity))
    return render_template_string(
        TEMPLATE,
        temp=round(temperature, 1),
        hum=round(humidity, 1),
        led_state="ON" if led.is_lit else "OFF",
        buzz_state="ON" if buzzer.is_active else "OFF",
        mqtt_status="connected" if mqtt_status["connected"] else "offline",
    )


@app.route("/api/state")
def api_state():
    temperature, humidity = read_dht()
    return jsonify({
        "temperature": round(temperature, 1),
        "humidity": round(humidity, 1),
        "led": "ON" if led.is_lit else "OFF",
        "buzzer": "ON" if buzzer.is_active else "OFF",
        "mqtt": mqtt_status["connected"],
        "timestamp": datetime.utcnow().isoformat() + "Z",
    })


@app.route("/health")
def health():
    return jsonify({"status": "ok", "mqtt": mqtt_status["connected"]})


if __name__ == "__main__":
    start_mqtt()
    app.run(host="0.0.0.0", port=5000)
