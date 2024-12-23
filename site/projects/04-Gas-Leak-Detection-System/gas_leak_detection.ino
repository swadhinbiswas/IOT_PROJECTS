#include <WiFi.h>
#include <WiFiClientSecure.h>
#include <UniversalTelegramBot.h>

const char* ssid = "YOUR_WIFI_SSID";
const char* password = "YOUR_WIFI_PASSWORD";
const char* botToken = "YOUR_BOT_TOKEN";
const char* chatID = "YOUR_CHAT_ID";

WiFiClientSecure client;
UniversalTelegramBot bot(botToken, client);

const int gasPin = 34;      // MQ sensor analog output
const int buzzerPin = 23;
const int ledPin = 2;
const int gasThreshold = 1800;

unsigned long lastAlert = 0;

void setup() {
  Serial.begin(115200);
  pinMode(gasPin, INPUT);
  pinMode(buzzerPin, OUTPUT);
  pinMode(ledPin, OUTPUT);

  WiFi.begin(ssid, password);
  while (WiFi.status() != WL_CONNECTED) { delay(500); Serial.print('.'); }
  Serial.println("\nWiFi connected");
  client.setInsecure();
  bot.sendMessage(chatID, "Gas Leak Detection System Online", "");
}

void loop() {
  int gasValue = analogRead(gasPin);
  Serial.print("Gas value: "); Serial.println(gasValue);

  if (gasValue > gasThreshold) {
    digitalWrite(buzzerPin, HIGH);
    digitalWrite(ledPin, HIGH);
    if (millis() - lastAlert > 5000) {
      bot.sendMessage(chatID, "🚨 Gas leak detected! Value: " + String(gasValue), "");
      lastAlert = millis();
    }
  } else {
    digitalWrite(buzzerPin, LOW);
    digitalWrite(ledPin, LOW);
  }
  delay(500);
}
