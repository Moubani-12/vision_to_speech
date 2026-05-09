import cv2
from cvzone.HandTrackingModule import HandDetector
import subprocess
import time

def speak(text):
    subprocess.Popen([
        'powershell', '-Command',
        f'Add-Type -AssemblyName System.Speech; '
        f'(New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak("{text}")'
    ])

cap = cv2.VideoCapture(0)
detector = HandDetector(detectionCon=0.8, maxHands=2)

last_gesture_right = ""
last_gesture_left = ""
last_spoken_time_right = 0
last_spoken_time_left = 0
cooldown = 3

def get_fingers(hand):
    lm = hand["lmList"]
    fingers = []

    # Thumb
    if hand["type"] == "Left":
        fingers.append(1 if lm[4][0] > lm[3][0] else 0)
    else:
        fingers.append(1 if lm[4][0] < lm[3][0] else 0)

    # Index, Middle, Ring, Pinky
    for tip, mid in [(8, 6), (12, 10), (16, 14), (20, 18)]:
        fingers.append(1 if lm[tip][1] < lm[mid][1] else 0)

    return fingers

def detect_universal_gesture(fingers):
    """Right hand - Universal gestures"""
    if fingers == [1, 1, 1, 1, 1]:
        return "Hello"
    elif fingers == [0, 0, 0, 0, 0]:
        return "Fist"
    elif fingers == [1, 0, 0, 0, 0]:
        return "Yes - Thumbs Up"
    elif fingers == [0, 0, 0, 0, 1]:
        return "No - Thumbs Down"
    elif fingers == [0, 1, 1, 0, 0]:
        return "Peace"
    elif fingers == [0, 1, 0, 0, 0]:
        return "Pointing"
    elif fingers == [0, 1, 1, 1, 0]:
        return "Three"
    elif fingers == [0, 1, 1, 1, 1]:
        return "Four"
    elif fingers == [1, 1, 0, 0, 1]:
        return "Rock On"
    elif fingers == [1, 0, 0, 0, 1]:
        return "Call Me"
    elif fingers == [1, 1, 1, 0, 0]:
        return "Three with Thumb"
    elif fingers == [1, 1, 1, 1, 0]:
        return "Four with Thumb"
    return ""

def detect_asl_letter(fingers):
    """Left hand - ASL Letters"""
    if fingers == [0, 0, 0, 0, 0]:
        return "ASL: A"
    elif fingers == [0, 1, 1, 1, 1]:
        return "ASL: B"
    elif fingers == [0, 1, 0, 0, 0]:
        return "ASL: D"
    elif fingers == [0, 1, 1, 0, 0]:
        return "ASL: V"
    elif fingers == [1, 0, 0, 0, 0]:
        return "ASL: L - No"
    elif fingers == [1, 0, 0, 0, 1]:
        return "ASL: Y"
    elif fingers == [0, 1, 1, 1, 0]:
        return "ASL: W"
    elif fingers == [1, 1, 1, 1, 1]:
        return "ASL: B or Open Hand"
    elif fingers == [1, 1, 0, 0, 0]:
        return "ASL: L"
    elif fingers == [0, 0, 0, 0, 1]:
        return "ASL: I"
    elif fingers == [1, 1, 1, 0, 0]:
        return "ASL: W or Three"
    elif fingers == [1, 1, 1, 1, 0]:
        return "ASL: Four"
    return ""

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    hands, frame = detector.findHands(frame, flipType=False)

    current_time = time.time()

    if hands:
        for hand in hands:
            raw_type = hand["type"]
            # Correct hand label after flip
            display_type = "Left" if raw_type == "Right" else "Right"
            fingers = get_fingers(hand)

            if display_type == "Right":
                # Right hand - Universal gestures
                gesture = detect_universal_gesture(fingers)
                color = (0, 255, 0)  # Green for right hand

                cv2.putText(frame, f"Right: {gesture}", (10, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, color, 2)
                cv2.putText(frame, f"Fingers: {fingers}", (10, 80),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)

                if gesture and gesture != last_gesture_right and current_time - last_spoken_time_right > cooldown:
                    print(f"Right Hand Speaking: {gesture}")
                    speak(gesture)
                    last_gesture_right = gesture
                    last_spoken_time_right = current_time

            elif display_type == "Left":
                # Left hand - ASL Letters
                gesture = detect_asl_letter(fingers)
                color = (255, 165, 0)  # Orange for left hand

                cv2.putText(frame, f"Left: {gesture}", (10, 130),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, color, 2)
                cv2.putText(frame, f"Fingers: {fingers}", (10, 160),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)

                if gesture and gesture != last_gesture_left and current_time - last_spoken_time_left > cooldown:
                    print(f"Left Hand Speaking: {gesture}")
                    speak(gesture)
                    last_gesture_left = gesture
                    last_spoken_time_left = current_time
    else:
        cv2.putText(frame, "No Hand Detected", (10, 50),
            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
        last_gesture_right = ""
        last_gesture_left = ""

    # Show legend on screen
    cv2.putText(frame, "Right Hand = Gestures | Left Hand = ASL", (10, frame.shape[0] - 10),
        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)

    cv2.imshow('Vision to Speech', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()