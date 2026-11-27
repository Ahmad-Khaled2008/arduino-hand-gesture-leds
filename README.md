# Arduino Hand Gesture LED Control

Control up to five LEDs using your hand gestures detected through a webcam.  
The Python application uses MediaPipe and OpenCV to recognize and count raised fingers, then sends the count to an Arduino through serial communication.

## Features

- Real-time hand detection through a webcam
- Finger counting for 0–5 fingers
- Automatic serial communication with Arduino
- Controls five LEDs independently
- Camera-only mode when Arduino is unavailable
- Automatically downloads the MediaPipe hand model
- Turns off all LEDs when the application is closed

## Technologies

- **Python**
- **OpenCV**
- **MediaPipe**
- **PySerial**
- **Arduino C++**

## Repository Structure

```text
arduino-hand-gesture-leds/
├── test.py
├── sketch_nov27a/
│   └── sketch_nov27a.ino
├── hand_landmarker.task
├── opencv.py.txt
└── README.md
```

## Hardware Requirements

- Arduino Uno
- 5 LEDs
- 5 × 220 Ω resistors
- USB cable
- Breadboard
- Jumper wires
- Computer with an available webcam

## Circuit Connections

Connect each LED with a resistor to one of the Arduino output pins.

| LED | Arduino Pin | Resistor |
| :--- | :--- | :--- |
| LED 1 | D2 | 220 Ω |
| LED 2 | D3 | 220 Ω |
| LED 3 | D4 | 220 Ω |
| LED 4 | D5 | 220 Ω |
| LED 5 | D6 | 220 Ω |

Each LED's negative leg (cathode) should connect to Arduino `GND`.

## How It Works

1. OpenCV captures a live video feed from the webcam.
2. MediaPipe detects the hand and identifies 21 hand landmarks.
3. The Python script determines whether each finger is raised.
4. The number of raised fingers is calculated.
5. The number is sent to the Arduino over USB serial communication.
6. The Arduino turns on that many LEDs.

For example:
- **0 fingers:** All LEDs remain off
- **1 finger:** LED 1 turns on
- **3 fingers:** LEDs 1–3 turn on
- **5 fingers:** All LEDs turn on

## Software Requirements

**Python**
- Python 3.8 or newer
- OpenCV
- MediaPipe
- PySerial

**Arduino**
- Arduino IDE
- An Arduino Uno or a compatible board

## Installation

### 1. Clone the Repository

```bash
git clone [https://github.com/Ahmad-Khaled2008/arduino-hand-gesture-leds.git](https://github.com/Ahmad-Khaled2008/arduino-hand-gesture-leds.git)
cd arduino-hand-gesture-leds
```

### 2. Install Python Dependencies

```bash
pip install opencv-python mediapipe pyserial
```

### 3. Upload the Arduino Code

1. Open `sketch_nov27a/sketch_nov27a.ino` in the Arduino IDE.
2. Connect the Arduino to the computer using USB.
3. Select the Arduino board:
   - **Tools → Board → Arduino Uno**
4. Select the correct USB port:
   - **Tools → Port**
5. Upload the sketch.

Make sure the Arduino Serial Monitor is closed before running the Python script.

## Configure the Serial Port

Open `test.py` and update `SERIAL_PORT`:

```python
SERIAL_PORT = 'COM3'
```

Common examples:
- **Windows:** `COM3`
- **Linux:** `/dev/ttyACM0`
- **macOS:** `/dev/cu.usbmodem*`

The baud rate must match in both scripts:

```text
9600
```

## Run the Project

Run the Python script from the project directory:

```bash
python test.py
```

A video window will open showing:
- Detected hand landmarks
- The number of raised fingers
- Real-time LED control

Press **Q** to stop the program. The script automatically sends `0` to turn off all LEDs.

## Troubleshooting

### Camera Not Opening
- Make sure another application is not using the webcam.
- Change the camera index if necessary:

```python
cap = cv2.VideoCapture(0)
```

Try `1` or `2` if your webcam is not at index `0`.

### Arduino Not Detected
- Verify the correct serial port.
- Reconnect the Arduino.
- Close the Arduino Serial Monitor.
- Confirm that the Arduino sketch was uploaded successfully.
- On Linux or macOS, the script might require serial permissions.

### LEDs Not Turning On
- Check all wiring.
- Verify the LED polarity.
- Confirm that the LED anodes connect to pins `D2–D6`.
- Confirm that each LED cathode connects to `GND` through a resistor.
- Make sure the Arduino baud rate is `9600`.

### Fingers Not Counting Correctly
- Use the camera in a brightly lit environment.
- Keep the hand clearly visible.
- Hold the gesture steady for a moment.
- Keep the hand away from visually complex backgrounds.

## Notes

- The Arduino sketch ignores any serial value outside `0–5`.
- The Python script only sends a value when the finger count changes.
- The MediaPipe model is downloaded automatically if `hand_landmarker.task` is missing.
- The project uses a mirror-view camera feed for easier interaction.
