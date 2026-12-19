# Voice Recognition App

A simple voice recognition app built with Streamlit. Click **Start Recording**, speak into your microphone, and view the recognized text in the app.

## Screenshots

### Ready to record

![Voice Recognition App ready to record](screenshots/voice-recognition-start.png)

### Recognition in progress

![Voice Recognition App showing recognition status and text](screenshots/voice-recognition-result.png)

## Requirements

- Python 3.8 or later
- A working microphone
- Internet access for Google Speech Recognition

## Run locally

1. (Optional) Create and activate a virtual environment.
2. Install the dependencies:

   ```bash
   pip install streamlit SpeechRecognition pyaudio
   ```

   `PyAudio` may require platform-specific setup. Follow its installation guidance if pip cannot find a compatible wheel for your system.

3. Start the app:

   ```bash
   streamlit run vr.py
   ```

4. Open the local URL printed by Streamlit and allow microphone access when prompted.

## How it works

The app records audio from the default microphone, adjusts for ambient noise, and calls the Google Speech Recognition service to transcribe the recording. Recognition requires an internet connection and depends on the service being available.

## Project files

- `vr.py` — Streamlit application
- `screenshots/` — README showcase images
