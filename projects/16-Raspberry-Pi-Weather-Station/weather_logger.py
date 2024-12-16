#!/usr/bin/env python3
"""Raspberry Pi weather logger: DHT11 + BMP180 to CSV, served by Flask."""
import csv, os, time, datetime
from flask import Flask, render_template_string
import Adafruit_DHT
import Adafruit_BMP.BMP085 as BMP085

LOG = os.path.expanduser('~/weather_log.csv')
sensor = BMP085.BMP085()
app = Flask(__name__)

def ensure_log():
    if not os.path.exists(LOG):
        with open(LOG,'w') as f: f.write('timestamp,temp_c,humidity,pressure_pa,altitude_m\n')

def read_weather():
    h, t = Adafruit_DHT.read_retry(Adafruit_DHT.DHT11, 17, retries=2)
    return (t or 0, h or 0, sensor.read_pressure(), sensor.read_altitude())

def log_once():
    t,h,p,a = read_weather()
    with open(LOG,'a') as f:
        f.write(f'{datetime.datetime.now().isoformat()},{t:.1f},{h:.1f},{p:.0f},{a:.1f}\n')
    return t,h,p,a

TEMPLATE = """<!doctype html><html><head><meta http-equiv='refresh' content='15'>
<title>Pi Weather Station</title><style>body{font-family:Arial;background:#0f172a;color:#e2e8f0;text-align:center;padding:40px}</style></head>
<body><h1>Raspberry Pi Weather Station</h1><p>Temperature: {{ t }} &deg;C</p>
<p>Humidity: {{ h }} %</p><p>Pressure: {{ p }} Pa</p><p>Altitude: {{ a }} m</p>
<p>Log: {{ log }}</p></body></html>"""

@app.route('/')
def index():
    t,h,p,a = log_once()
    return render_template_string(TEMPLATE,t=round(t,1),h=round(h,1),p=round(p),a=round(a,1),log=LOG)

if __name__ == '__main__':
    ensure_log()
    app.run(host='0.0.0.0', port=5000)
