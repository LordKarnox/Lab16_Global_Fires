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
