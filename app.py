import streamlit as st

st.set_page_config(
    page_title="Solar System Calculator",
    page_icon="☀️",
    layout="centered"
)

st.title("☀️ Solar System Recommendation Calculator")

st.write("""
Enter your monthly electricity consumption and adjust the assumptions if needed.
The calculator will estimate:

- Recommended Solar System Size (kW)
- Recommended Battery Capacity (kWh)
""")

# Inputs
monthly_units = st.number_input(
    "Monthly Consumption (Units / kWh)",
    min_value=1.0,
    value=900.0,
    step=50.0
)

day_percent = st.slider(
    "Daytime Consumption (%)",
    min_value=0,
    max_value=100,
    value=40
)

night_percent = 100 - day_percent

sun_hours = st.slider(
    "Peak Sun Hours per Day",
    min_value=3.0,
    max_value=8.0,
    value=5.0,
    step=0.5
)

efficiency = st.slider(
    "System Efficiency (%)",
    min_value=50,
    max_value=100,
    value=80
)

battery_dod = st.slider(
    "Battery Depth of Discharge (%)",
    min_value=50,
    max_value=100,
    value=80
)

# Calculations
daily_consumption = monthly_units / 30

day_consumption = daily_consumption * day_percent / 100
night_consumption = daily_consumption * night_percent / 100

total_daily_energy = day_consumption + night_consumption

solar_kw = total_daily_energy / (
    sun_hours * (efficiency / 100)
)

battery_kwh = night_consumption / (
    battery_dod / 100
)

st.divider()

st.subheader("📊 Results")

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Recommended Solar System",
        f"{solar_kw:.1f} kW"
    )

with col2:
    st.metric(
        "Recommended Battery Capacity",
        f"{battery_kwh:.1f} kWh"
    )

st.divider()

st.subheader("Energy Breakdown")

st.write(f"**Daily Consumption:** {daily_consumption:.2f} kWh")
st.write(f"**Day Consumption ({day_percent}%):** {day_consumption:.2f} kWh")
st.write(f"**Night Consumption ({night_percent}%):** {night_consumption:.2f} kWh")

st.info(
    """
    Assumptions:
    - Solar system generates power during daylight hours.
    - Battery stores energy required for night consumption.
    - System efficiency includes inverter and wiring losses.
    - Battery capacity is adjusted for Depth of Discharge (DoD).
    """
)