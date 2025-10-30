import streamlit as st

st.set_page_config(page_title="AI Patch Dashboard", layout="wide")

st.title("🩺 AI-Powered Cardiac Patch Monitor")

# Simple dashboard sections
col1, col2, col3 = st.columns(3)
col1.metric("Heart Rate", "72 bpm", "+2")
col2.metric("Blood Pressure", "118/75 mmHg", "-3")
col3.metric("Oxygen Saturation", "98%", "+1)

st.subheader("Live ECG Feed")
st.line_chart({"ECG": [0.1, 0.5, 0.2, 0.7, 0.3, 0.6]})

st.write("✅ Basic app running. We will upgrade step-by-step.")
