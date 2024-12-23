#!/usr/bin/env python3
"""
Historical charts for the ESP32 Smart Irrigation project.

Reads soil moisture and pump state from a ThingSpeak channel and renders
interactive Chart.js graphs. Run this on a PC, Raspberry Pi or any machine
with network access to api.thingspeak.com.

Environment variables:
  THINGSPEAK_CHANNEL_ID  required - numeric channel ID
  THINGSPEAK_READ_KEY    optional - read API key for a private channel
  THINGSPEAK_RESULTS     optional - number of points (default 96)

Author: Swadhin Biswas - github.com/swadhinbiswas
"""
import os
from datetime import datetime

import requests
from flask import Flask, jsonify, render_template_string

app = Flask(__name__)

CHANNEL_ID = os.getenv("THINGSPEAK_CHANNEL_ID", "")
READ_KEY = os.getenv("THINGSPEAK_READ_KEY", "")
RESULTS = int(os.getenv("THINGSPEAK_RESULTS", "96"))
API = f"https://api.thingspeak.com/channels/{CHANNEL_ID}/feeds.json"

TEMPLATE = """<!doctype html><html><head><meta charset='utf-8'>
<meta name='viewport' content='width=device-width,initial-scale=1'>
<title>Irrigation History</title>
<script src='https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.min.js'></script>
<style>
 body{font-family:Arial,Helvetica,sans-serif;background:#0f172a;color:#e2e8f0;margin:0;padding:28px}
 h1{margin:0 0 4px;font-size:26px}.sub{color:#94a3b8;font-size:13px;margin-bottom:22px}
 .grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:18px}
 .card{background:#1e293b;padding:18px;border-radius:16px;min-height:270px}
 .stat{font-size:22px;color:#4ade80;font-weight:bold}
 a{color:#38bdf8;text-decoration:none}
</style></head><body>
<h1>ESP32 Smart Irrigation - History</h1>
<div class='sub'>ThingSpeak channel {{ channel or 'not configured' }} · {{ points }} points ·
<a href='/api/history'>/api/history</a></div>
{% if error %}<div class='card'><p style='color:#f87171'>{{ error }}</p></div>{% endif %}
<div class='grid'>
 <div class='card'><h3>Soil moisture (analog)</h3>
  <p class='stat'>latest: {{ latest }}</p><canvas id='moisture'></canvas></div>
 <div class='card'><h3>Pump activity (1 = ON)</h3><canvas id='pump'></canvas></div>
</div>
<script>
const rows = {{ rows | tojson }};
const labels = rows.map(r => r.created_at.slice(11,16));
new Chart(document.getElementById('moisture'), {type:'line',
 data:{labels:labels,datasets:[{label:'Moisture',data:rows.map(r=>r.moisture),
  borderColor:'#22c55e',backgroundColor:'rgba(34,197,94,.15)',fill:true,tension:.3,pointRadius:2}]},
 options:{responsive:true,maintainAspectRatio:false,scales:{y:{beginAtZero:true}}}});
new Chart(document.getElementById('pump'), {type:'bar',
 data:{labels:labels,datasets:[{label:'Pump',data:rows.map(r=>r.pump),
  backgroundColor:'#38bdf8',borderRadius:4}]},
 options:{responsive:true,maintainAspectRatio:false,scales:{y:{min:0,max:1,ticks:{stepSize:1}}}}});
</script></body></html>"""


def fetch_history():
    if not CHANNEL_ID:
        return [], "Set THINGSPEAK_CHANNEL_ID to enable history charts."
    params = {"results": RESULTS}
    if READ_KEY:
        params["api_key"] = READ_KEY
    try:
        response = requests.get(API, params=params, timeout=10)
        response.raise_for_status()
        feeds = response.json().get("feeds", [])
    except Exception as exc:  # pragma: no cover - network dependent
        return [], f"Could not reach ThingSpeak: {exc}"

    rows = []
    for feed in feeds:
        moisture = feed.get("field1")
        pump = feed.get("field2")
        if moisture is None or pump is None:
            continue
        rows.append({
            "created_at": feed.get("created_at", ""),
            "moisture": int(float(moisture)),
            "pump": int(float(pump)),
        })
    if not rows:
        return [], "Channel has no moisture/pump data yet."
    return rows, None


@app.route("/")
def index():
    rows, error = fetch_history()
    latest = rows[-1]["moisture"] if rows else "n/a"
    return render_template_string(TEMPLATE, rows=rows, error=error,
                                  channel=CHANNEL_ID, points=len(rows), latest=latest)


@app.route("/api/history")
def api_history():
    rows, error = fetch_history()
    return jsonify({"ok": error is None, "error": error, "points": len(rows), "data": rows})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
