cd C:\Users\win11\Desktop\GestureLEDs

Set-Content -Path .\README.md -Value @'
# Hand Gesture LED Control (Arduino + OpenCV / MediaPipe)

Control 5 LEDs connected to an Arduino UNO using real-time finger/hand gestures tracked via webcam in Python (`opencv-python`, `mediapipe`, and `pyserial`).

## Hardware Connections
- **LED 1:** Pin -> `D2` (with resistor to `GND`)
- **LED 2:** Pin -> `D3` (with resistor to `GND`)
- **LED 3:** Pin -> `D4` (with resistor to `GND`)
- **LED 4:** Pin -> `D5` (with resistor to `GND`)
- **LED 5:** Pin -> `D6` (with resistor to `GND`)

## Setup & Run
1. Upload the Arduino sketch using the Arduino IDE and close **Serial Monitor**.
2. Install Python dependencies:
   ```bash
   pip install opencv-python mediapipe pyserial