/*
 * ESP32-CAM style security camera snapshot project.
 * For a real AI-Thinker ESP32-CAM, select "AI Thinker ESP32-CAM" board.
 * This sketch sends a Telegram photo when a PIR sensor detects motion.
 */
#include <WiFi.h>
#include <WiFiClientSecure.h>
#include <UniversalTelegramBot.h>

const char* ssid = "YOUR_WIFI_SSID";
const char* password = "YOUR_WIFI_PASSWORD";
const char* botToken = "YOUR_BOT_TOKEN";
const char* chatID = "YOUR_CHAT_ID";

WiFiClientSecure client;
UniversalTelegramBot bot(botToken, client);

const int pirPin = 13;
const int flashLed = 4;
unsigned long lastMotion = 0;

void setup() {
  Serial.begin(115200);
  pinMode(pirPin, INPUT);
  pinMode(flashLed, OUTPUT);
  digitalWrite(flashLed, LOW);

  WiFi.begin(ssid, password);
  while (WiFi.status() != WL_CONNECTED) { delay(500); Serial.print('.'); }
  client.setInsecure();
  bot.sendMessage(chatID, "ESP32-CAM security node online", "");
}

// Camera capture requires esp32-camera driver initialization on real hardware.
// This demo sends an alert message; add camera.capture and bot.sendPhoto using
// the ESP32-CAM example as a base when using the actual camera module.
void loop() {
  if (digitalRead(pirPin) == HIGH && millis() - lastMotion > 10000) {
    lastMotion = millis();
    digitalWrite(flashLed, HIGH);
    bot.sendMessage(chatID, "Motion detected! Camera event triggered.", "");
    delay(500);
    digitalWrite(flashLed, LOW);
  }
  delay(200);
}
