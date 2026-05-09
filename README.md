# Vision to Speech System

An AI-powered real-time hand gesture and sign language recognition system that speaks detected gestures aloud.

## Features
- Real-time hand detection using webcam
- Right hand: Universal gesture recognition (Thumbs Up, Peace, Fist, etc.)
- Left hand: ASL letter recognition (A, B, D, V, L, Y, W, etc.)
- Instant audio output using Windows Text-to-Speech

## Technologies
- Python 3.11
- OpenCV
- MediaPipe
- cvzone
- PowerShell TTS

## How to Run

Install dependencies:
py -3.11 -m pip install opencv-python mediapipe==0.10.5 cvzone

Run the system:
py -3.11 vision_to_speech.py

## Controls
- Right Hand = Universal Gestures
- Left Hand = ASL Letters
- Press Q to quit