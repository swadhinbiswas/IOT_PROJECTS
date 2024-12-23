#include <WiFi.h>
#include <WebServer.h>
#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

#define SCREEN_WIDTH 128
#define SCREEN_HEIGHT 64
#define OLED_ADDR 0x3C
Adafruit_SSD1306 display(SCREEN_WIDTH, SCREEN_HEIGHT, &Wire, -1);
WebServer server(80);

const char* ssid = "YOUR_WIFI_SSID";
const char* password = "YOUR_WIFI_PASSWORD";
const int gasPin = 34;
const int ledPin = 2;
int airValue = 0;

String page() {
  String s = "<!DOCTYPE html><html><head><meta http-equiv='refresh' content='5'>";
  s += "<meta name='viewport' content='width=device-width,initial-scale=1'><title>Air Quality</title>";
  s += "<style>body{font-family:Arial;background:#0f172a;color:#e2e8f0;text-align:center;padding:40px}.v{font-size:36px;color:#38bdf8}</style></head><body>";
  s += "<h1>ESP32 Air Quality Monitor</h1><p>Analog sensor value</p><div class='v'>" + String(airValue) + "</div>";
  s += "<p>" + String(airValue > 1500 ? "Poor air quality - ventilate!" : "Air quality OK") + "</p></body></html>";
  return s;
}

void setup() {
  Serial.begin(115200);
  pinMode(gasPin, INPUT);
  pinMode(ledPin, OUTPUT);
  Wire.begin(21, 22);
  if (!display.begin(SSD1306_SWITCHCAPVCC, OLED_ADDR)) {
    Serial.println("OLED init failed");
  } else {
    display.clearDisplay(); display.setTextSize(1); display.setTextColor(WHITE);
    display.setCursor(0,0); display.println("Air Quality Monitor"); display.display();
  }
  WiFi.begin(ssid, password);
  while (WiFi.status() != WL_CONNECTED) { delay(500); Serial.print('.'); }
  Serial.println("\nIP: " + WiFi.localIP().toString());
  server.on("/", [](){ server.send(200, "text/html", page()); });
  server.begin();
}

void loop() {
  long sum = 0;
  for (int i=0;i<10;i++){ sum += analogRead(gasPin); delay(20); }
  airValue = sum/10;
  bool poor = airValue > 1500;
  digitalWrite(ledPin, poor ? HIGH : LOW);

  if (display.height()) {
    display.clearDisplay(); display.setTextSize(1); display.setTextColor(WHITE);
    display.setCursor(0,0); display.println("Air Quality");
    display.setTextSize(2); display.setCursor(0,18); display.print(airValue);
    display.setTextSize(1); display.setCursor(0,48); display.println(poor ? "POOR - Ventilate!" : "GOOD");
    display.display();
  }

  server.handleClient();
  delay(1000);
}
