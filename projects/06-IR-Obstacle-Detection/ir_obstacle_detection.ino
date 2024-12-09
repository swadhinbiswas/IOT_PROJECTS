const int irPin = 13;
const int buzzerPin = 23;
const int ledPin = 2;

void setup() {
  Serial.begin(115200);
  pinMode(irPin, INPUT);
  pinMode(buzzerPin, OUTPUT);
  pinMode(ledPin, OUTPUT);
  Serial.println("IR Obstacle Detection Ready");
}

void loop() {
  int obstacle = digitalRead(irPin);
  // Many IR modules output LOW when object detected; adjust if needed.
  if (obstacle == LOW) {
    Serial.println("Obstacle detected!");
    digitalWrite(buzzerPin, HIGH);
    digitalWrite(ledPin, HIGH);
  } else {
    digitalWrite(buzzerPin, LOW);
    digitalWrite(ledPin, LOW);
  }
  delay(100);
}
