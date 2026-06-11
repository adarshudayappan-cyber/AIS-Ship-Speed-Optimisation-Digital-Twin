import streamlit as st
import pandas as pd

ship_df = pd.read_csv(
    "cleaned_ship_data.csv"
)

st.set_page_config(
    page_title="Ship Digital Twin",
    layout="wide"
)

st.title("🚢 Ship Digital Twin")
st.subheader("CSCL LONG BEACH")
distance_km = ship_df["distance_km"].sum()

current_speed = ship_df["sog"].mean()

current_fuel = ship_df["fuel_index"].sum()

current_emissions = ship_df["emissions_index"].sum()
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Distance (km)",
        round(distance_km, 2)
    )

with col2:
    st.metric(
        "Average Speed (knots)",
        round(current_speed, 2)
    )

with col3:
    st.metric(
        "Fuel Index",
        round(current_fuel, 0)
    )

with col4:
    st.metric(
        "Emissions Index",
        round(current_emissions, 0)
    )
    st.subheader("Speed Optimisation")

optimised_speed = st.slider(
    "Select Optimised Speed (knots)",
    min_value=10.0,
    max_value=20.0,
    value=round(current_speed, 1),
    step=0.1
)
optimised_fuel = current_fuel * (
    optimised_speed / current_speed
) ** 3

optimised_emissions = current_emissions * (
    optimised_speed / current_speed
) ** 3
col5, col6 = st.columns(2)

with col5:
    st.metric(
        "Optimised Fuel Index",
        round(optimised_fuel, 0)
    )

with col6:
    st.metric(
        "Optimised Emissions Index",
        round(optimised_emissions, 0)
    )
fuel_saved = (
    current_fuel
    - optimised_fuel
)

emissions_saved = (
    current_emissions
    - optimised_emissions
)
fuel_reduction = (
    (current_fuel - optimised_fuel)
    / current_fuel
) * 100 
emissions_reduction = (
    (current_emissions - optimised_emissions)
    / current_emissions
) * 100 
col7, col8, col9, col10 = st.columns(4)

with col7:
    st.metric(
        "Fuel Saved",
        f"{fuel_saved:,.0f}"
    )

with col8:
    st.metric(
        "Fuel Reduction (%)",
        f"{fuel_reduction:.2f}%"
    )

with col9:
    st.metric(
        "CO₂ Saved",
        f"{emissions_saved:,.0f}"
    )

with col10:
    st.metric(
        "CO₂ Reduction (%)",
        f"{emissions_reduction:.2f}%"
    )
current_time_hours = (
    distance_km /
    (current_speed * 1.852)
)

optimised_time_hours = (
    distance_km /
    (optimised_speed * 1.852)
)

time_delay_hours = (
    optimised_time_hours
    - current_time_hours
)
col11, col12, col13 = st.columns(3)

with col11:
    st.metric(
        "Current Voyage Time (h)",
        f"{current_time_hours:.1f}"
    )

with col12:
    st.metric(
        "Optimised Voyage Time (h)",
        f"{optimised_time_hours:.1f}"
    )

with col13:
    st.metric(
        "Additional Time (h)",
        f"{time_delay_hours:.1f}"
    )
speeds = [
    current_speed,
    15,
    14,
    13
]

results = []

for speed in speeds:

    fuel = current_fuel * (
        speed / current_speed
    ) ** 3

    emissions = current_emissions * (
        speed / current_speed
    ) ** 3

    voyage_time = (
        distance_km /
        (speed * 1.852)
    )

    fuel_saving = (
        (current_fuel - fuel)
        / current_fuel
    ) * 100

    emission_saving = (
        (current_emissions - emissions)
        / current_emissions
    ) * 100

    results.append([
        round(speed, 1),
        round(voyage_time, 1),
        round(fuel_saving, 1),
        round(emission_saving, 1)
    ])
comparison_df = pd.DataFrame(
    results,
    columns=[
        "Speed (knots)",
        "Voyage Time (h)",
        "Fuel Saving (%)",
        "Emission Saving (%)"
    ]
)
st.subheader(
    "Speed Scenario Comparison"
)

st.dataframe(
    comparison_df,
    use_container_width=True
)
st.subheader("Vessel Route")

st.map(
    ship_df[
        ["latitude", "longitude"]
    ]
)
      