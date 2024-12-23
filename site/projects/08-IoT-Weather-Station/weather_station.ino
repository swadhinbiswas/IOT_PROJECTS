#include <WiFi.h>
#include <WebServer.h>
#include "DHT.h"
#include <Wire.h>
#include <Adafruit_BMP085.h>

#define DHTPIN 4
#define DHTTYPE DHT11

const char* ssid = "YOUR_WIFI_SSID";
const char* password = "YOUR_WIFI_PASSWORD";

DHT dht(DHTPIN, DHTTYPE);
Adafruit_BMP085 bmp;
WebServer server(80);

void handleRoot() {
  float h = dht.readHumidity();
  float t = dht.readTemperature();
  float p = bmp.readPressure() / 100.0; // hPa
  float alt = bmp.readAltitude();

  String html = "<!DOCTYPE html><html><head><meta name='viewport' content='width=device-width,initial-scale=1'>";
  html += "<meta http-equiv='refresh' content='5'><title>IoT Weather Station</title>";
  html += "<style>body{font-family:Arial;background:#0f172a;color:#e2e8f0;text-align:center;padding:30px}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:16px;max-width:800px;margin:0 auto}.card{background:#1e293b;padding:20px;border-radius:14px}.v{font-size:28px;font-weight:bold;color:#38bdf8}</style></head><body>";
  html += "<h1>IoT Weather Station</h1><div class='grid'>";
  html += "<div class='card'><div>Temperature</div><div class='v'>" + String(t,1) + " &deg;C</div></div>";
  html += "<div class='card'><div>Humidity</div><div class='v'>" + String(h,1) + " %</div></div>";
  html += "<div class='card'><div>Pressure</div><div class='v'>" + String(p,1) + " hPa</div></div>";
  html += "<div class='card'><div>Altitude</div><div class='v'>" + String(alt,1) + " m</div></div>";
  html += "</div></body></html>";
  server.send(200, "text/html", html);
}

void setup() {
  Serial.begin(115200);
  dht.begin();
  Wire.begin();
  if (!bmp.begin()) {
    Serial.println("BMP180/BMP085 not found. Check wiring.");
  }
  WiFi.begin(ssid, password);
  while (WiFi.status() != WL_CONNECTED) { delay(500); Serial.print('.'); }
  Serial.println("\nIP: " + WiFi.localIP().toString());
  server.on("/", handleRoot);
  server.begin();
}

void loop() { server.handleClient(); }
