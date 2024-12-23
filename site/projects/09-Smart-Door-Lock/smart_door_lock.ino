#include <SPI.h>
#include <MFRC522.h>
#include <Servo.h>

#define SS_PIN 10
#define RST_PIN 9
#define SERVO_PIN 3
#define GREEN_LED 4
#define RED_LED 5
#define BUZZER 6

MFRC522 rfid(SS_PIN, RST_PIN);
Servo lockServo;

byte authorizedUID[] = {0x0B, 0x23, 0x9B, 0x15};

bool isAuthorized() {
  for (byte i = 0; i < rfid.uid.size; i++) {
    if (rfid.uid.uidByte[i] != authorizedUID[i]) return false;
  }
  return true;
}

void setup() {
  Serial.begin(9600);
  SPI.begin();
  rfid.PCD_Init();
  lockServo.attach(SERVO_PIN);
  lockServo.write(0); // locked
  pinMode(GREEN_LED, OUTPUT);
  pinMode(RED_LED, OUTPUT);
  pinMode(BUZZER, OUTPUT);
  Serial.println("Smart Door Lock Ready");
}

void loop() {
  if (!rfid.PICC_IsNewCardPresent() || !rfid.PICC_ReadCardSerial()) return;

  Serial.print("UID:");
  for (byte i = 0; i < rfid.uid.size; i++) {
    Serial.print(rfid.uid.uidByte[i], HEX); Serial.print(' ');
  }
  Serial.println();

  if (isAuthorized()) {
    Serial.println("Access granted - unlocking");
    digitalWrite(GREEN_LED, HIGH);
    lockServo.write(90);
    delay(3000);
    lockServo.write(0);
    digitalWrite(GREEN_LED, LOW);
  } else {
    Serial.println("Access denied");
    digitalWrite(RED_LED, HIGH);
    digitalWrite(BUZZER, HIGH);
    delay(1000);
    digitalWrite(RED_LED, LOW);
    digitalWrite(BUZZER, LOW);
  }

  rfid.PICC_HaltA();
  rfid.PCD_StopCrypto1();
}
