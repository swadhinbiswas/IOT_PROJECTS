#include <WiFi.h>

// WiFi credentials - update before uploading
const char *ssid = "YOUR_WIFI_SSID";
const char *password = "YOUR_WIFI_PASSWORD";

// Ultrasonic sensor pins
const int trigPin = 2;
const int echoPin = 4;

// Buzzer pin
const int buzzerPin = 5;

long duration;
float distance;
WiFiServer server(80);

float readDistanceCm() {
  digitalWrite(trigPin, LOW);
  delayMicroseconds(2);
  digitalWrite(trigPin, HIGH);
  delayMicroseconds(10);
  digitalWrite(trigPin, LOW);
  duration = pulseIn(echoPin, HIGH, 30000);
  if (duration == 0) return -1;
  return duration * 0.034 / 2.0;
}

void setup() {
  Serial.begin(115200);
  pinMode(trigPin, OUTPUT);
  pinMode(echoPin, INPUT);
  pinMode(buzzerPin, OUTPUT);

  Serial.print("Connecting to WiFi");
  WiFi.begin(ssid, password);
  while (WiFi.status() != WL_CONNECTED) {
    delay(1000);
    Serial.print(".");
  }
  Serial.println("\nConnected to WiFi.");
  Serial.print("ESP32 IP Address: ");
  Serial.println(WiFi.localIP());

  server.begin();
}

void loop() {
  distance = readDistanceCm();

  Serial.print("Distance: ");
  Serial.print(distance);
  Serial.println(" cm");

  if (distance > 0 && distance <= 20.0) {
    digitalWrite(buzzerPin, HIGH);
  } else {
    digitalWrite(buzzerPin, LOW);
  }

  WiFiClient client = server.available();
  if (client) {
    Serial.println("New Client Connected!");
    String request = client.readStringUntil('\r');
    Serial.println(request);

    client.println("HTTP/1.1 200 OK");
    client.println("Content-Type: text/html");
    client.println("Connection: close");
    client.println();
    client.println("<!DOCTYPE HTML><html><head><meta name='viewport' content='width=device-width,initial-scale=1'>");
    client.println("<meta http-equiv='refresh' content='2'><title>ESP32 Ultrasonic Monitor</title>");
    client.println("<style>body{font-family:Arial;background:#0f172a;color:#e2e8f0;text-align:center;padding:40px} .card{background:#1e293b;padding:24px;border-radius:16px;display:inline-block;min-width:280px} .alert{color:#f87171;font-weight:bold}</style></head><body>");
    client.println("<div class='card'><h1>ESP32 Ultrasonic Sensor</h1>");
    client.print("<p>Distance: <b>");
    client.print(distance);
    client.println(" cm</b></p>");
    if (distance > 0 && distance <= 20.0) {
      client.println("<p class='alert'>Alert! Object Detected.</p>");
    } else {
      client.println("<p style='color:#4ade80'>Area Clear</p>");
    }
    client.println("</div></body></html>");
    delay(1);
    client.stop();
    Serial.println("Client Disconnected.");
  }

  delay(500);
}
