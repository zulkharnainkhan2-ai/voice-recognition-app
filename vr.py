import streamlit as st
import speech_recognition as sr

st.title("🎤 Voice Recognition App")

st.write("Click the button and start speaking...")

if st.button("Start Recording"):
    recognizer = sr.Recognizer()
    
    with sr.Microphone() as source:
        st.info("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

        st.success("Processing...")

        try:
            text = recognizer.recognize_google(audio)
            st.subheader("Recognized Text:")
            st.write(text)
        except sr.UnknownValueError:
            st.error("Could not understand the audio.")
        except sr.RequestError:
            st.error("Could not request results from Google Speech Recognition service.")