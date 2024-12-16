#!/usr/bin/env python3
"""Raspberry Pi Smart Home Dashboard - DHT11 + LED + buzzer + web UI."""
import time
from flask import Flask, render_template_string
from gpiozero import LED, Buzzer, Device
try:
    import Adafruit_DHT
except ImportError:
    Adafruit_DHT = None

DHT_PIN = 17
LED_PIN = 18
BUZZER_PIN = 27

led = LED(LED_PIN)
buzzer = Buzzer(BUZZER_PIN)
app = Flask(__name__)

TEMPLATE = """<!doctype html><html><head><meta charset='utf-8'>
<meta name='viewport' content='width=device-width,initial-scale=1'>
<meta http-equiv='refresh' content='5'><title>Pi Smart Home</title>
<style>body{font-family:Arial;background:#0f172a;color:#e2e8f0;text-align:center;padding:40px}
.card{background:#1e293b;padding:24px;border-radius:16px;display:inline-block;min-width:320px}
button{padding:10px 18px;margin:6px;border:0;border-radius:8px;background:#2563eb;color:white}
</style></head><body><div class='card'><h1>Raspberry Pi Smart Home</h1>
<p>Temperature: <b>{{ temp }}</b> &deg;C</p><p>Humidity: <b>{{ hum }}</b> %</p>
<p>LED: <b>{{ led_state }}</b></p>
<form method='post'><button name='action' value='toggle'>Toggle LED</button>
<button name='action' value='alarm'>Test Buzzer</button></form></div></body></html>"""

def read_dht():
    if Adafruit_DHT is None:
        return 24.0, 45.0
    h, t = Adafruit_DHT.read_retry(Adafruit_DHT.DHT11, DHT_PIN, retries=2, delay_seconds=1)
    return (t or 0), (h or 0)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request_method() == 'POST':
        from flask import request
        action = request.form.get('action')
        if action == 'toggle':
            led.toggle()
        elif action == 'alarm':
            buzzer.beep(0.2, 0.2, 3, background=True)
    t, h = read_dht()
    return render_template_string(TEMPLATE, temp=round(t,1), hum=round(h,1),
                                  led_state='ON' if led.is_lit else 'OFF')

def request_method():
    from flask import request
    return request.method

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
