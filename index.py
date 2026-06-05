python
import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt
import folium
from folium.plugins import HeatMap

# Load the dataset into a pandas DataFrame
data = pd.read_csv('abu_dhabi_real_estate_transactions.csv')

# Preview the data
print(data.head())

# Cleaning and processing the data
data['transaction_date'] = pd.to_datetime(data['transaction_date'])
data['price'] = pd.to_numeric(data['price'], errors='coerce')
data['latitude'] = pd.to_numeric(data['latitude'], errors='coerce')
data['longitude'] = pd.to_numeric(data['longitude'], errors='coerce')

# Create a GeoDataFrame for mapping
gdf = gpd.GeoDataFrame(
    data,
    geometry=gpd.points_from_xy(data.longitude, data.latitude)
)

# Create a heatmap
map_center = [24.4539, 54.3773]  # Coordinates for Abu Dhabi
m = folium.Map(location=map_center, zoom_start=12)

heat_data = [
    [row['latitude'], row['longitude'], row['price']] for index, row in data.iterrows()
    if not pd.isnull(row['latitude']) and not pd.isnull(row['longitude']) and not pd.isnull(row['price'])
]

HeatMap(heat_data).add_to(m)

# Save the map to an HTML file
m.save('abu_dhabi_real_estate_heatmap.html')
