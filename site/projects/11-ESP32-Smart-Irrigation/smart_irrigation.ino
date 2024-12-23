/*
 * ESP32 Smart Irrigation System
 * Author: Swadhin Biswas | github.com/swadhinbiswas
 */
#include <WiFi.h>
#include <HTTPClient.h>

const char* ssid = "YOUR_WIFI_SSID";
const char* password = "YOUR_WIFI_PASSWORD";
const char* thingspeakApiKey = "YOUR_THINGSPEAK_WRITE_KEY";

const int soilPin = 34;     // analog soil moisture
const int relayPin = 26;    // active-low relay module
const int ledPin = 2;

int dryThreshold = 2500;    // calibrate for your sensor/soil
unsigned long pumpStartedAt = 0;
const unsigned long maxPumpMs = 15000;

void setup() {
  Serial.begin(115200);
  pinMode(soilPin, INPUT);
  pinMode(relayPin, OUTPUT);
  pinMode(ledPin, OUTPUT);
  digitalWrite(relayPin, HIGH); // relay OFF (active-low)

  WiFi.begin(ssid, password);
  while (WiFi.status() != WL_CONNECTED) { delay(500); Serial.print('.'); }
  Serial.println("\nWiFi connected");
}

int readSoil() {
  long sum = 0;
  for (int i = 0; i < 10; i++) { sum += analogRead(soilPin); delay(20); }
  return sum / 10;
}

void setPump(bool on) {
  digitalWrite(relayPin, on ? LOW : HIGH);
  digitalWrite(ledPin, on ? HIGH : LOW);
  if (on) pumpStartedAt = millis();
}

void sendToThingSpeak(int moisture, bool pump) {
  if (WiFi.status() != WL_CONNECTED) return;
  HTTPClient http;
  String url = "http://api.thingspeak.com/update?api_key=" + String(thingspeakApiKey)
             + "&field1=" + String(moisture) + "&field2=" + String(pump ? 1 : 0);
  http.begin(url);
  int code = http.GET();
  Serial.printf("ThingSpeak HTTP: %d\n", code);
  http.end();
}

void loop() {
  int moisture = readSoil();
  Serial.print("Moisture: "); Serial.println(moisture);

  if (moisture > dryThreshold && digitalRead(relayPin) == HIGH) {
    setPump(true);
    Serial.println("Soil dry -> pump ON");
  }
  if (digitalRead(relayPin) == LOW && millis() - pumpStartedAt > maxPumpMs) {
    setPump(false);
    Serial.println("Max pump time reached -> pump OFF");
  }
  if (moisture < dryThreshold / 2 && digitalRead(relayPin) == LOW) {
    setPump(false);
    Serial.println("Soil wet enough -> pump OFF");
  }

  static unsigned long lastUpload = 0;
  if (millis() - lastUpload > 30000) {
    sendToThingSpeak(moisture, digitalRead(relayPin) == LOW);
    lastUpload = millis();
  }
  delay(1000);
}
