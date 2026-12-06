"""
Program Name: Map Global Fire Data
Author: Boston Deevech
Purpose: Read the world_fires_1_day.csv file and plot the first 1,000 fires
         on an interactive world map with plotly. The brightness of each fire
         sets the marker color and size, the date is shown as hover text,
         and a color bar is displayed. The map is saved to global_fires.html.
Starter Code: No starter code was used. The approach follows the earthquake
              mapping example in the textbook (Problem 16-9).
Date: 12/06/2026
"""

import csv

import plotly.express as ex

FILENAME = 'world_fires_1_day.csv'
NUM_ROWS = 1000

# Open the CSV file and read the header row to find each column's index.
with open(FILENAME, encoding='utf-8') as f:
    reader = csv.reader(f)
    header_row = next(reader)

    lat_index = header_row.index('latitude')
    lon_index = header_row.index('longitude')
    bright_index = header_row.index('brightness')
    date_index = header_row.index('acq_date')

    # Build the lists of longitudes, latitudes, brightness values, and dates.
    lons, lats, brights, hover_texts = [], [], [], []
    for row_num, row in enumerate(reader):
        # Only process the first 1,000 data entries to keep the map readable.
        if row_num >= NUM_ROWS:
            break

        try:
            lat = float(row[lat_index])
            lon = float(row[lon_index])
            bright = float(row[bright_index])
            date = row[date_index]
        except (ValueError, IndexError):
            # Skip any row with missing or invalid data.
            print(f"Skipping invalid data on row {row_num + 2}.")
        else:
            lats.append(lat)
            lons.append(lon)
            brights.append(bright)
            hover_texts.append(date)

# Plot the fires on a world map. plotly.express builds a Scattergeo trace
# from the latitude and longitude lists. Brightness sets each marker's size
# and color, and the date is shown when hovering over a fire.
title = 'Global Fires'
fig = ex.scatter_geo(lat=lats, lon=lons, size=brights, color=brights,
                     title=title,
                     color_continuous_scale='YlOrRd',
                     labels={'color': 'Brightness'},
                     projection='natural earth',
                     hover_name=hover_texts,
                     )

# Save the interactive map to an HTML file and open it in the browser.
fig.write_html('global_fires.html')
fig.show()
