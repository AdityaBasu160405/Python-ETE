import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import folium

# Q3. Read CSV file, display first 5 records and total destinations
df = pd.read_csv('karnataka_tourism_visualization.csv')
print("First five records:")
print(df.head())
print("\nTotal number of tourist destinations:", len(df))

# Q4. Extract monthly visitor counts and display using imshow()
months = ['jan_visitors', 'feb_visitors', 'mar_visitors', 'apr_visitors', 'may_visitors', 'jun_visitors']
month_labels = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
visitor_data = df[months].values

plt.figure(figsize=(8, 5))
plt.imshow(visitor_data, aspect='auto')
plt.xticks(ticks=np.arange(len(month_labels)), labels=month_labels)
plt.yticks(ticks=np.arange(len(df)), labels=df['destination'])
plt.xlabel('Months')
plt.ylabel('Tourist Destinations')
plt.title('Monthly Visitor Counts (Jan - Jun)')
plt.tight_layout()
plt.show()

# Q5. Heatmap with 'hot' colormap and colorbar
plt.figure(figsize=(8, 5))
img = plt.imshow(visitor_data, cmap='hot', aspect='auto')
plt.colorbar(img, label='Visitor Count')
plt.xticks(ticks=np.arange(len(month_labels)), labels=month_labels)
plt.yticks(ticks=np.arange(len(df)), labels=df['destination'])
plt.xlabel('Months')
plt.ylabel('Tourist Destinations')
plt.title('Visitor Counts Heatmap (Hot Colormap)')
plt.tight_layout()
plt.show()

# Q6. Two subplots with 'viridis' and 'gray' colormaps
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

im1 = axes[0].imshow(visitor_data, cmap='viridis', aspect='auto')
axes[0].set_title('Visitor Counts - Viridis Colormap')
axes[0].set_xticks(np.arange(len(month_labels)))
axes[0].set_xticklabels(month_labels)
axes[0].set_yticks(np.arange(len(df)))
axes[0].set_yticklabels(df['destination'])
fig.colorbar(im1, ax=axes[0])

im2 = axes[1].imshow(visitor_data, cmap='gray', aspect='auto')
axes[1].set_title('Visitor Counts - Gray Colormap')
axes[1].set_xticks(np.arange(len(month_labels)))
axes[1].set_xticklabels(month_labels)
axes[1].set_yticks(np.arange(len(df)))
axes[1].set_yticklabels(df['destination'])
fig.colorbar(im2, ax=axes[1])

plt.tight_layout()
plt.show()

# Q7. Geographical scatter plot using latitude and longitude
plt.figure(figsize=(8, 6))
plt.scatter(df['longitude'], df['latitude'], color='blue')
plt.xlabel('Longitude')
plt.ylabel('Latitude')
plt.title('Geographical Locations of Tourist Destinations in Karnataka')
plt.grid(True)
plt.tight_layout()
plt.show()

# Q8. Enhanced scatter plot with labels, category colors, and legend
plt.figure(figsize=(10, 7))
categories = df['category'].unique()
colors = plt.cm.tab10(np.linspace(0, 1, len(categories)))

for category, color in zip(categories, colors):
    subset = df[df['category'] == category]
    plt.scatter(subset['longitude'], subset['latitude'], label=category, color=color, s=80)

for _, row in df.iterrows():
    plt.text(row['longitude'] + 0.05, row['latitude'] + 0.05, row['destination'], fontsize=9)

plt.xlabel('Longitude')
plt.ylabel('Latitude')
plt.title('Karnataka Tourist Destinations by Category')
plt.legend(title='Tourist Category')
plt.grid(True)
plt.tight_layout()
plt.show()

# Q9. Interactive Folium map with Markers saved as tourism_map.html
karnataka_map = folium.Map(
    location=[df['latitude'].mean(), df['longitude'].mean()],
    zoom_start=7,
    tiles='https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}',
    attr='Esri'
)

for _, row in df.iterrows():
    popup_text = f"<b>{row['destination']}</b><br>Category: {row['category']}"
    folium.Marker(
        location=[row['latitude'], row['longitude']],
        popup=folium.Popup(popup_text, max_width=250)
    ).add_to(karnataka_map)

karnataka_map.save('tourism_map.html')

# Q10. Calculate total visitors, add proportional CircleMarkers, and save as tourism_popularity.html
df['total_visitors'] = df[months].sum(axis=1)

for _, row in df.iterrows():
    popup_text = f"<b>{row['destination']}</b><br>Total Visitors: {row['total_visitors']}"
    folium.CircleMarker(
        location=[row['latitude'], row['longitude']],
        radius=row['total_visitors'] / 1500,
        color='crimson',
        fill=True,
        fill_color='crimson',
        fill_opacity=0.5,
        popup=folium.Popup(popup_text, max_width=250)
    ).add_to(karnataka_map)

karnataka_map.save('tourism_popularity.html')
print("\nMaps successfully saved as 'tourism_map.html' and 'tourism_popularity.html'.")