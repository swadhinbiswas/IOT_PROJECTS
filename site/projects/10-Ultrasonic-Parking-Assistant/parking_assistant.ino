const int trigPin = 9;
const int echoPin = 10;
const int greenLed = 2;
const int yellowLed = 3;
const int redLed = 4;
const int buzzerPin = 5;

long readDistanceCm() {
  digitalWrite(trigPin, LOW);
  delayMicroseconds(2);
  digitalWrite(trigPin, HIGH);
  delayMicroseconds(10);
  digitalWrite(trigPin, LOW);
  long duration = pulseIn(echoPin, HIGH, 30000);
  return duration * 0.034 / 2;
}

void setup() {
  Serial.begin(9600);
  pinMode(trigPin, OUTPUT);
  pinMode(echoPin, INPUT);
  pinMode(greenLed, OUTPUT);
  pinMode(yellowLed, OUTPUT);
  pinMode(redLed, OUTPUT);
  pinMode(buzzerPin, OUTPUT);
  Serial.println("Parking Assistant Ready");
}

void loop() {
  long d = readDistanceCm();
  Serial.print("Distance: "); Serial.println(d);

  digitalWrite(greenLed, LOW);
  digitalWrite(yellowLed, LOW);
  digitalWrite(redLed, LOW);
  digitalWrite(buzzerPin, LOW);

  if (d <= 0) {
    // no reading
  } else if (d > 50) {
    digitalWrite(greenLed, HIGH);
  } else if (d > 20) {
    digitalWrite(yellowLed, HIGH);
  } else {
    digitalWrite(redLed, HIGH);
    digitalWrite(buzzerPin, HIGH);
  }
  delay(200);
}
