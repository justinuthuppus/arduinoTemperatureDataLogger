void setup() {
  Serial.begin(9600); // This is to set the Baud of the board. Be sure to set your Serial Monitor to this as well.
}

void loop() {
  int rawValue = analogRead(A0);
  Serial.println(rawValue);
  delay(500);
}
