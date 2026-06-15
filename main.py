import time
import cv2
import mediapipe as mp
import pyautogui
# Mediapipe Hand Setup
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)
mp_draw = mp.solutions.drawing_utils

# Camera Setup
cap = cv2.VideoCapture(0)

# Cooldowns
last_screenshot = 0
last_action = 0
screenshot_cooldown = 2
volume_cooldown = 0.4

def detect_fingers(hand_landmarks, hand_label):
    fingers = []
    # Thumb logic (relative to the hand's raw orientation)
    if hand_label == "Right":
        fingers.append(1 if hand_landmarks.landmark[4].x < hand_landmarks.landmark[3].x else 0)
    else:
        fingers.append(1 if hand_landmarks.landmark[4].x > hand_landmarks.landmark[3].x else 0)
        
    # Other fingers
    tips = [8, 12, 16, 20]
    for tip in tips:
        fingers.append(1 if hand_landmarks.landmark[tip].y < hand_landmarks.landmark[tip - 2].y else 0)
    return fingers

while True:
    success, frame = cap.read()
    if not success:
        break

    # Fix 1: Convert to RGB and process tracking BEFORE flipping.
    # This ensures "Right" hand tracking matches your physical right hand.
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)

    # Flip the display frame so it feels natural to look at
    frame = cv2.flip(frame, 1)
    text = "Show Gesture"

    if results.multi_hand_landmarks and results.multi_handedness:
        for idx, hand_landmarks in enumerate(results.multi_hand_landmarks):
            hand_label = results.multi_handedness[idx].classification[0].label

            # Draw landmarks directly on the mirrored display frame
            mp_draw.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            fingers = detect_fingers(hand_landmarks, hand_label)
            current_time = time.time()
            
            # Screenshot = Index + Middle Finger
            if fingers == [0, 1, 1, 0, 0]:
                if current_time - last_screenshot > screenshot_cooldown:
                    filename = f"screenshot_{int(current_time)}.png"
                    pyautogui.screenshot().save(filename)
                    text = "Screenshot Taken"
                    last_screenshot = current_time
                else:
                    text = "Wait..."
            # Volume Up = Only Index Finger
            elif fingers == [0, 1, 0, 0, 0]:
                if current_time - last_action > volume_cooldown:
                    pyautogui.press("volumeup")
                    text = "Volume Up"
                    last_action = current_time
            # Volume Down = Only Ring Finger
            elif fingers == [0, 0, 0, 1, 0]:
                if current_time - last_action > volume_cooldown:
                    pyautogui.press("volumedown")
                    text = "Volume Down"
                    last_action = current_time
            else:
                text = f"Fingers: {sum(fingers)}"

    cv2.putText(frame, text, (30, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    cv2.imshow("AI LAB PROJECT", frame)

    # Fix 2: Changed "t" to "q" to match standard practices
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()