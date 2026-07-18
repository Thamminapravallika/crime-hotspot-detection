import streamlit as st
import pandas as pd
import folium
from streamlit_folium import folium_static

st.title("Crime Hotspot Detection using Machine Learning")

df = pd.read_csv("data/output.csv")

# Select state
state = st.selectbox("Select State", sorted(df['state'].unique()))

filtered = df[df['state'] == state]

st.subheader("Crime Data")
st.dataframe(filtered)

# Map
center = [filtered['latitude'].mean(), filtered['longitude'].mean()]
m = folium.Map(location=center, zoom_start=6)

for _, row in filtered.iterrows():
    if row['cluster'] == -1:
        color = 'blue'
    elif row['crime_density'] > 15:
        color = 'red'
    else:
        color = 'orange'

    folium.CircleMarker(
        location=[row['latitude'], row['longitude']],
        radius=6,
        color=color,
        fill=True
    ).add_to(m)

folium_static(m)

# Alerts
st.subheader("Crime Alert System")

high = len(filtered[filtered['crime_density'] > 15])

if high > 10:
    st.error("High Crime Hotspot Detected 🚨")
elif high > 5:
    st.warning("Moderate Crime ⚠")
else:
    st.success("Low Crime Level ✅")
    

