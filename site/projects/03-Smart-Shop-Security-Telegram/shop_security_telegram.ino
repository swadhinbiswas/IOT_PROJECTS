/*
 * Smart Shop Security System with Telegram Alerts
 * Board: ESP32 (adapt pins for ESP8266 if needed)
 * Author: Swadhin Biswas
 */

#include <WiFi.h>
#include <WiFiClientSecure.h>
#include <UniversalTelegramBot.h>
#include <ArduinoJson.h>

const char* ssid = "YOUR_WIFI_SSID";
const char* password = "YOUR_WIFI_PASSWORD";
const char* botToken = "YOUR_BOT_TOKEN";
const char* chatID = "YOUR_CHAT_ID";

WiFiClientSecure client;
UniversalTelegramBot bot(botToken, client);

// Sensor pins (ESP32)
const int trigPin = 18;
const int echoPin = 19;
const int pirPin = 2;
const int irPin = 13;
const int gasPin = 34;   // analog-capable pin
const int buzzerPin = 23;

const int gasThreshold = 1800; // adjust after calibration
const int distanceThresholdCm = 25;

unsigned long lastAlertMs = 0;
const unsigned long alertCooldownMs = 3000;

float readDistanceCm() {
  digitalWrite(trigPin, LOW);
  delayMicroseconds(2);
  digitalWrite(trigPin, HIGH);
  delayMicroseconds(10);
  digitalWrite(trigPin, LOW);
  long duration = pulseIn(echoPin, HIGH, 30000);
  if (duration == 0) return -1;
  return duration * 0.034 / 2.0;
}

void activateBuzzer() {
  digitalWrite(buzzerPin, HIGH);
  delay(400);
  digitalWrite(buzzerPin, LOW);
}

bool canAlert() {
  if (millis() - lastAlertMs < alertCooldownMs) return false;
  lastAlertMs = millis();
  return true;
}

void sendAlert(const String &msg) {
  Serial.println(msg);
  if (canAlert()) {
    bot.sendMessage(chatID, msg, "");
    activateBuzzer();
  }
}

void setup() {
  Serial.begin(115200);
  pinMode(trigPin, OUTPUT);
  pinMode(echoPin, INPUT);
  pinMode(pirPin, INPUT);
  pinMode(irPin, INPUT);
  pinMode(gasPin, INPUT);
  pinMode(buzzerPin, OUTPUT);

  WiFi.begin(ssid, password);
  Serial.print("Connecting to Wi-Fi");
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println("\nConnected to Wi-Fi");
  client.setInsecure(); // For simple demo; use proper cert validation in production
  bot.sendMessage(chatID, "Shop Security System is Online!", "");
}

void loop() {
  float distance = readDistanceCm();
  int pirState = digitalRead(pirPin);
  int irState = digitalRead(irPin);
  int gasValue = analogRead(gasPin);

  Serial.printf("Distance: %.1f cm | PIR: %d | IR: %d | Gas: %d\n", distance, pirState, irState, gasValue);

  if (distance > 0 && distance < distanceThresholdCm) {
    sendAlert("🚨 Ultrasonic Alert: Object detected at " + String(distance, 1) + " cm");
  }
  if (pirState == HIGH) {
    sendAlert("🚨 Motion Detected by PIR sensor!");
  }
  if (irState == HIGH) {
    sendAlert("🚨 IR Sensor Alert: Object detected!");
  }
  if (gasValue > gasThreshold) {
    sendAlert("🚨 Gas/Smoke Alert! Sensor value: " + String(gasValue));
  }

  delay(250);
}
