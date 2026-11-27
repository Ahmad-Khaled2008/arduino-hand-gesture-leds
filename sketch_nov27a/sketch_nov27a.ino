const int ledPins[] = {2, 3, 4, 5, 6}; // Pins for the 5 LEDs
const int numLeds = 5;

void setup() {
  Serial.begin(9600); // Match this baud rate in Python
  for (int i = 0; i < numLeds; i++) {
    pinMode(ledPins[i], OUTPUT);
    digitalWrite(ledPins[i], LOW);
  }
}

void loop() {
  if (Serial.available() > 0) {
    char received = Serial.read();
    
    // Check if the character is between '0' and '5'
    if (received >= '0' && received <= '5') {
      int fingerCount = received - '0'; // Convert ASCII char to integer

      // Turn on LEDs up to fingerCount, turn off the rest
      for (int i = 0; i < numLeds; i++) {
        if (i < fingerCount) {
          digitalWrite(ledPins[i], HIGH);
        } else {
          digitalWrite(ledPins[i], LOW);
        }
      }
    }
  }
}