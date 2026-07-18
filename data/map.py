import pandas as pd
import folium

df = pd.read_csv("data/output.csv")

center = [df['latitude'].mean(), df['longitude'].mean()]
m = folium.Map(location=center, zoom_start=12)

for _, row in df.iterrows():
    color = 'red' if row['cluster'] != -1 else 'blue'
    
    folium.CircleMarker(
        location=[row['latitude'], row['longitude']],
        radius=4,
        color=color,
        fill=True
    ).add_to(m)

m.save("crime_map.html")

print("Map Created Successfully")