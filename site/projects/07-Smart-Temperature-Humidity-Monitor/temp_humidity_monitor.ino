#include <WiFi.h>
#include <WebServer.h>
#include "DHT.h"

#define DHTPIN 4
#define DHTTYPE DHT11

const char* ssid = "YOUR_WIFI_SSID";
const char* password = "YOUR_WIFI_PASSWORD";

DHT dht(DHTPIN, DHTTYPE);
WebServer server(80);

void handleRoot() {
  float h = dht.readHumidity();
  float t = dht.readTemperature();
  String html = "<!DOCTYPE html><html><head><meta name='viewport' content='width=device-width,initial-scale=1'>";
  html += "<meta http-equiv='refresh' content='5'><title>Temp & Humidity</title>";
  html += "<style>body{font-family:Arial;background:#0f172a;color:#e2e8f0;text-align:center;padding:40px}.card{background:#1e293b;padding:24px;border-radius:16px;display:inline-block}</style></head><body>";
  html += "<div class='card'><h1>Environment Monitor</h1>";
  if (isnan(h) || isnan(t)) {
    html += "<p>Failed to read from DHT sensor</p>";
  } else {
    html += "<p>Temperature: <b>" + String(t,1) + " &deg;C</b></p>";
    html += "<p>Humidity: <b>" + String(h,1) + " %</b></p>";
  }
  html += "</div></body></html>";
  server.send(200, "text/html", html);
}

void setup() {
  Serial.begin(115200);
  dht.begin();
  WiFi.begin(ssid, password);
  while (WiFi.status() != WL_CONNECTED) { delay(500); Serial.print('.'); }
  Serial.println("\nWiFi connected: " + WiFi.localIP().toString());
  server.on("/", handleRoot);
  server.begin();
}

void loop() {
  server.handleClient();
}
