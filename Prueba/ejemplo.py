import requests
import pandas as pd
import matplotlib.pyplot as plt
import fastf1
from fastf1 import plotting

url = "https://api.jolpi.ca/ergast/f1/drivers/"

session = fastf1.get_session(2024, 'Mexico', 'Q')
session.load()

fig, ax = plt.subplots(figsize = (8,5))

for driver in ('NOR', 'PER', 'SAI', 'VER'):
    laps = session.laps.pick_drivers(driver).pick_quicklaps().reset_index()
    style = plotting.get_driver_style(identifier=driver, style=['color', 'linestyle'], session=session)
    ax.plot(laps['LapTime'], **style, label=driver)

ax.set_xlabel('Lap Number')
ax.set_ylabel('Lap Time')
ax.legend()

plt.show()