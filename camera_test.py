import cv2
import sys

print("Testing camera availability...")

# Test different camera indexes
for i in range(5):
    cap = cv2.VideoCapture(i)
    if cap.isOpened():
        ret, frame = cap.read()
        if ret:
            print(f"✓ Camera {i}: Available ({frame.shape[1]}x{frame.shape[0]})")
        else:
            print(f"✗ Camera {i}: Opened but can't read frames")
        cap.release()
    else:
        print(f"✗ Camera {i}: Not available")

print("\nIf no cameras are available:")
print("1. Check if your webcam is connected and enabled")
print("2. Close other applications that might be using the camera")
print("3. Try restarting your computer")
print("4. Update your camera drivers")