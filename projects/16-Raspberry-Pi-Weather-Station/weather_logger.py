#!/usr/bin/env python3
"""
Raspberry Pi Weather Station
DHT11 + BMP180 -> CSV log, live dashboard and historical Chart.js charts.

Author: Swadhin Biswas - github.com/swadhinbiswas
"""
import csv
import datetime
import os

import Adafruit_BMP.BMP085 as BMP085
import Adafruit_DHT
from flask import Flask, jsonify, render_template_string, request

LOG = os.getenv("WEATHER_LOG", os.path.expanduser("~/weather_log.csv"))
MAX_HISTORY = int(os.getenv("WEATHER_HISTORY", "200"))
FIELDS = ["timestamp", "temp_c", "humidity", "pressure_pa", "altitude_m"]

sensor = BMP085.BMP085()
app = Flask(__name__)


def ensure_log():
    if not os.path.exists(LOG):
        with open(LOG, "w", newline="") as handle:
            csv.DictWriter(handle, fieldnames=FIELDS).writeheader()


def read_weather():
    humidity, temperature = Adafruit_DHT.read_retry(Adafruit_DHT.DHT11, 17, retries=2)
    return (temperature or 0.0, humidity or 0.0,
            sensor.read_pressure(), sensor.read_altitude())


def log_once():
    temp, hum, pressure, altitude = read_weather()
    with open(LOG, "a", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writerow({
            "timestamp": datetime.datetime.now().isoformat(timespec="seconds"),
            "temp_c": f"{temp:.1f}", "humidity": f"{hum:.1f}",
            "pressure_pa": f"{pressure:.0f}", "altitude_m": f"{altitude:.1f}",
        })
    return temp, hum, pressure, altitude


def read_history():
    if not os.path.exists(LOG):
        return []
    with open(LOG, newline="") as handle:
        rows = [row for row in csv.DictReader(handle) if row.get("timestamp")]
    return rows[-MAX_HISTORY:]


INDEX_TEMPLATE = """<!doctype html><html><head><meta http-equiv='refresh' content='15'>
<meta name='viewport' content='width=device-width,initial-scale=1'>
<title>Pi Weather Station</title><style>
body{font-family:Arial;background:#0f172a;color:#e2e8f0;text-align:center;padding:40px}
.v{font-size:26px;color:#38bdf8;font-weight:bold}a{color:#4ade80}
</style></head><body><h1>Raspberry Pi Weather Station</h1>
<p>Temperature <span class='v'>{{ t }}</span> &deg;C</p>
<p>Humidity <span class='v'>{{ h }}</span> %</p>
<p>Pressure <span class='v'>{{ p }}</span> Pa</p>
<p>Altitude <span class='v'>{{ a }}</span> m</p>
<p><a href='/history'>View historical charts &rarr;</a> |
<a href='/api/hhistory'>JSON history</a></p>
<p style='font-size:12px;color:#94a3b8'>Log: {{ log }}</p></body></html>"""

HISTORY_TEMPLATE = """<!doctype html><html><head><meta charset='utf-8'>
<meta name='viewport' content='width=device-width,initial-scale=1'>
<title>Weather History</title>
<script src='https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.min.js'></script>
<style>
body{font-family:Arial;background:#0f172a;color:#e2e8f0;margin:0;padding:28px}
h1{margin:0 0 4px}.sub{color:#94a3b8;font-size:13px;margin-bottom:20px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:18px}
.card{background:#1e293b;padding:18px;border-radius:16px;min-height:270px}
a{color:#38bdf8;text-decoration:none}
table{border-collapse:collapse;width:100%;font-size:12px;margin-top:12px}
th,td{padding:6px;border-bottom:1px solid #334155;text-align:left}
</style></head><body>
<h1>Weather History</h1>
<div class='sub'>{{ points }} logged points · <a href='/'>live view</a> ·
<a href='/api/hhistory'>/api/hhistory</a></div>
<div class='grid'>
 <div class='card'><h3>Temperature &amp; humidity</h3><canvas id='th'></canvas></div>
 <div class='card'><h3>Pressure</h3><canvas id='p'></canvas></div>
</div>
<div class='card' style='margin-top:18px'><h3>Latest readings</h3>
<table><tr><th>Time</th><th>Temp</th><th>Humidity</th><th>Pressure</th><th>Altitude</th></tr>
{% for r in latest %}<tr><td>{{ r.timestamp[11:19] }}</td><td>{{ r.temp_c }} &deg;C</td>
<td>{{ r.humidity }} %</td><td>{{ r.pressure_pa }} Pa</td><td>{{ r.altitude_m }} m</td></tr>{% endfor %}
</table></div>
<script>
const rows = {{ rows | tojson }};
const labels = rows.map(r => r.timestamp.slice(11,16));
new Chart(document.getElementById('th'), {type:'line',
 data:{labels:labels,datasets:[
  {label:'Temp °C',data:rows.map(r=>+r.temp_c),borderColor:'#f87171',yAxisID:'y',tension:.3,pointRadius:2},
  {label:'Humidity %',data:rows.map(r=>+r.humidity),borderColor:'#38bdf8',yAxisID:'y1',tension:.3,pointRadius:2}]},
 options:{responsive:true,maintainAspectRatio:false,
  scales:{y:{position:'left'},y1:{position:'right',grid:{drawOnChartArea:false}}}}});
new Chart(document.getElementById('p'), {type:'line',
 data:{labels:labels,datasets:[{label:'Pressure Pa',data:rows.map(r=>+r.pressure_pa),
  borderColor:'#a78bfa',backgroundColor:'rgba(167,139,250,.12)',fill:true,tension:.3,pointRadius:2}]},
 options:{responsive:true,maintainAspectRatio:false}});
</script></body></html>"""


@app.route("/")
def index():
    temp, hum, pressure, altitude = log_once()
    return render_template_string(INDEX_TEMPLATE, t=round(temp, 1), h=round(hum, 1),
                                  p=round(pressure), a=round(altitude, 1), log=LOG)


@app.route("/history")
def history():
    rows = read_history()
    return render_template_string(HISTORY_TEMPLATE, rows=rows, points=len(rows),
                                  latest=list(reversed(rows[-10:])))


@app.route("/api/hhistory")
def api_history():
    rows = read_history()
    return jsonify({"ok": True, "points": len(rows), "data": rows})


@app.route("/health")
def health():
    return jsonify({"status": "ok", "log": LOG, "points": len(read_history())})


if __name__ == "__main__":
    ensure_log()
    app.run(host="0.0.0.0", port=5000)
