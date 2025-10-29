import streamlit as st
import requests
import json

# Backend endpoint (update if hosted elsewhere)
API_URL = "http://127.0.0.1:8000/api/v1/predict"

st.set_page_config(page_title="Cement Kiln Optimization", layout="centered")

st.title("🧠 Cement Kiln AI Optimizer")
st.markdown("Enter your process parameters and get AI-based recommendations.")

# Text input area for JSON data
st.subheader("📥 Input Data (JSON)")
sample_json = {
    "timestamp": "2025-10-29T10:00:00Z",
    "kiln_temp": 1450,
    "coal_feed_rate": 8.2,
    "alt_fuel_rate": 2.5,
    "o2_content": 3.1,
    "humidity": 32
}
user_input = st.text_area(
    "Paste your JSON input here:",
    value=json.dumps(sample_json, indent=4),
    height=200,
)

if st.button("🚀 Generate Prediction"):
    try:
        # Parse JSON input
        input_data = json.loads(user_input)

        # Send POST request to backend
        with st.spinner("Fetching prediction from backend..."):
            response = requests.post(API_URL, json=input_data)

        if response.status_code == 200:
            result = response.json()
            st.success("✅ Prediction received!")
            st.json(result)
        else:
            st.error(f"❌ Error {response.status_code}: {response.text}")

    except json.JSONDecodeError:
        st.error("Invalid JSON format. Please check your input.")
    except requests.exceptions.ConnectionError:
        st.error("⚠️ Cannot connect to backend. Make sure FastAPI server is running.")

st.markdown("---")
st.caption("Powered by Random Forest Model · Streamlit UI · FastAPI Backend")
