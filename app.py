import streamlit as st
import pandas as pd
import os
from datetime import datetime

st.set_page_config(
    page_title="Predictive Maintenance System",
    page_icon="⚙️",
    layout="wide"
)

FILE = "machine_data.csv"

st.title("⚙️ AI-Based Predictive Maintenance System")
st.caption("Industrial Machine Health Monitoring Dashboard")

st.divider()

# Create CSV file if it does not exist
if not os.path.exists(FILE):
    pd.DataFrame(columns=[
        "Date and Time",
        "Machine ID",
        "Temperature",
        "Vibration",
        "Machine Status"
    ]).to_csv(FILE, index=False)

# Read saved records
data = pd.read_csv(FILE)

# Dashboard summary
total = len(data)
normal = len(data[data["Machine Status"] == "NORMAL"])
maintenance = len(data[data["Machine Status"] == "MAINTENANCE REQUIRED"])

st.subheader("Dashboard Overview")

c1, c2, c3 = st.columns(3)

c1.metric("Total Readings", total)
c2.metric("Normal", normal)
c3.metric("Maintenance Required", maintenance)

st.divider()

# Machine monitoring
st.subheader("Machine Monitoring")

machine_id = st.text_input("Machine ID", value="M101")

col1, col2 = st.columns(2)

with col1:
    temperature = st.number_input(
        "Temperature (°C)",
        min_value=0.0,
        max_value=200.0,
        value=75.0
    )

with col2:
    vibration = st.number_input(
        "Vibration Level",
        min_value=0.0,
        max_value=100.0,
        value=12.0
    )

if st.button("CHECK MACHINE STATUS", type="primary"):

    if temperature > 80 or vibration > 15:
        status = "MAINTENANCE REQUIRED"
        st.error("⚠️ Warning! Abnormal machine condition detected.")
    else:
        status = "NORMAL"
        st.success("✅ Machine is operating normally.")

    new_record = pd.DataFrame([{
        "Date and Time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "Machine ID": machine_id,
        "Temperature": temperature,
        "Vibration": vibration,
        "Machine Status": status
    }])

    new_record.to_csv(FILE, mode="a", header=False, index=False)

    st.info(f"Machine Status: {status}")

    st.rerun()

st.divider()

# Saved records
st.subheader("Saved Machine Records")

data = pd.read_csv(FILE)

if not data.empty:
    st.dataframe(data, use_container_width=True)

    csv = data.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download Records (CSV)",
        csv,
        "machine_data.csv",
        "text/csv"
    )
else:
    st.info("No machine records available yet.")

st.divider()

st.caption("Predictive Maintenance System | Python Web Application")
