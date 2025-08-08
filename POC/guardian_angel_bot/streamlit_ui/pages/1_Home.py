# streamlit_ui/pages/1_Home.py
import streamlit as st
import requests
import os
from urllib.parse import urljoin
from datetime import datetime
from streamlit_webrtc import webrtc_streamer, WebRtcMode
import numpy as np

st.set_page_config(page_title="Guardian Angel - Home", layout="wide")

BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")

st.title("Guardian Angel - User Simulation")

# --- User Selection ---
st.header("1. Select User")
# In a real app, this would be dynamic. For PoC, we'll use a simple text input.
user_id = st.text_input("Enter a User ID to simulate", "user_test_01")

if not user_id:
    st.warning("Please enter a User ID to proceed.")
    st.stop()

st.info(f"Simulating actions for **{user_id}**")

# --- Simulation Controls ---
st.header("2. Trigger an Alert")

col1, col2 = st.columns(2)

# --- Text-based Alert ---
with col1:
    st.subheader("Text-based Alert")
    text_message = st.text_area("Enter distress message here:")
    if st.button("Send Text Alert"):
        if text_message:
            payload = {
                "user_id": user_id,
                "timestamp": datetime.utcnow().isoformat(),
                "transcript": text_message,
            }
            try:
                resp = requests.post(urljoin(BACKEND_URL, "/distress/analyze"), json=payload)
                if resp.status_code == 200:
                    st.success("Text alert sent successfully!")
                    st.json(resp.json())
                else:
                    st.error(f"Error sending alert: {resp.text}")
            except Exception as e:
                st.error(f"Could not connect to backend: {e}")
        else:
            st.warning("Please enter a message.")

# --- Panic Button ---
with col1:
    st.subheader("Silent Alarm")
    if st.button("🚨 ACTIVATE PANIC BUTTON 🚨", key="panic_button"):
        try:
            resp = requests.post(urljoin(BACKEND_URL, f"/distress/panic?user_id={user_id}"))
            if resp.status_code == 200:
                st.success("Panic alert sent successfully!")
                st.json(resp.json())
            else:
                st.error(f"Error sending panic alert: {resp.text}")
        except Exception as e:
            st.error(f"Could not connect to backend: {e}")


# --- Audio-based Alert ---
with col2:
    st.subheader("Voice-based Alert")
    st.write("Click 'start' to record audio from your microphone.")

    webrtc_ctx = webrtc_streamer(
        key="audio-recorder",
        mode=WebRtcMode.SENDONLY,
        audio_receiver_size=1024,
        media_stream_constraints={"video": False, "audio": True},
    )

    if not webrtc_ctx.state.playing:
        st.info("Recorder is off.")
    else:
        st.success("🔴 Recording... Speak now.")

    if st.button("Send Recorded Audio"):
        if webrtc_ctx.audio_receiver:
            try:
                audio_frames = webrtc_ctx.audio_receiver.get_frames(timeout=1)
                if not audio_frames:
                    st.warning("No audio received. Please record something first.")
                else:
                    # Combine audio frames
                    sound_chunk = np.concatenate([af.to_ndarray() for af in audio_frames])
                    # In a real app, you'd save to a proper format. Here we send bytes.
                    audio_bytes = sound_chunk.tobytes()

                    payload = {
                        "user_id": user_id,
                        "timestamp": datetime.utcnow().isoformat(),
                        "audio_bytes": audio_bytes.hex(), # Send as hex string
                    }
                    resp = requests.post(urljoin(BACKEND_URL, "/distress/analyze"), json=payload)
                    if resp.status_code == 200:
                        st.success("Audio alert sent successfully!")
                        st.json(resp.json())
                    else:
                        st.error(f"Error sending audio alert: {resp.text}")

            except Exception as e:
                st.error(f"Error processing audio: {e}")
        else:
            st.warning("Audio receiver not available. Is the recorder running?")
