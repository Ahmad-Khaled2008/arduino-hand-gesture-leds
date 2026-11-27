import cv2
import serial
import time
import os
import urllib.request
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

# --- Configuration ---
SERIAL_PORT = 'COM3'  # Change to your Arduino port (e.g., 'COM4' or '/dev/ttyACM0')
BAUD_RATE = 9600
MODEL_PATH = 'hand_landmarker.task'

# Download the MediaPipe model if not present
if not os.path.exists(MODEL_PATH):
    print("Downloading hand_landmarker.task model...")
    url = "https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task"
    urllib.request.urlretrieve(url, MODEL_PATH)

# Connect to Arduino
try:
    arduino = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
    time.sleep(2)  # Wait for Arduino to reset
    print(f"Connected to Arduino on {SERIAL_PORT}")
except Exception as e:
    print(f"Could not connect to Arduino: {e}. Running in camera-only mode.")
    arduino = None

# Initialize MediaPipe Hand Landmarker
base_options = python.BaseOptions(model_asset_path=MODEL_PATH)
options = vision.HandLandmarkerOptions(
    base_options=base_options,
    num_hands=1,
    min_hand_detection_confidence=0.6,
    min_tracking_confidence=0.6
)
detector = vision.HandLandmarker.create_from_options(options)

cap = cv2.VideoCapture(0)
last_sent = -1

# Landmark IDs for fingertips: Thumb, Index, Middle, Ring, Pinky
TIP_IDS = [4, 8, 12, 16, 20]

def count_fingers(landmarks, handedness):
    fingers = []
    
    # Thumb: compare X coordinates depending on Left vs Right hand
    if handedness == "Right":
        fingers.append(1 if landmarks[4].x < landmarks[3].x else 0)
    else:
        fingers.append(1 if landmarks[4].x > landmarks[3].x else 0)

    # Other 4 fingers: tip Y coordinate higher (smaller value) than PIP joint (tip - 2)
    for tip_id in TIP_IDS[1:]:
        fingers.append(1 if landmarks[tip_id].y < landmarks[tip_id - 2].y else 0)

    return sum(fingers)

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    # Flip frame horizontally for a mirror-view experience
    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)

    result = detector.detect(mp_image)
    finger_count = 0

    if result.hand_landmarks:
        hand_landmarks = result.hand_landmarks[0]
        handedness = result.handedness[0][0].category_name
        finger_count = count_fingers(hand_landmarks, handedness)

        # Draw landmarks on screen
        h, w, _ = frame.shape
        for lm in hand_landmarks:
            cx, cy = int(lm.x * w), int(lm.y * h)
            cv2.circle(frame, (cx, cy), 5, (0, 255, 0), -1)

    # Only send data over Serial when the count changes (prevents flooding Arduino)
    if finger_count != last_sent:
        if arduino and arduino.is_open:
            arduino.write(str(finger_count).encode())
        last_sent = finger_count

    # Display count on screen
    cv2.putText(frame, f"Fingers: {finger_count}", (30, 60),
                cv2.FONT_HERSHEY_SIMPLEX, 1.5, (255, 0, 0), 3)
    cv2.imshow("Finger Counter LED Control", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
if arduino:
    arduino.write(b'0')  # Turn off LEDs on exit
    arduino.close()