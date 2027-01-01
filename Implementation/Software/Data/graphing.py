import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv('FirstTestRun.csv')

df['Timestamp'] = pd.to_datetime(df['Timestamp'])
start = df['Timestamp'].iloc[0]
elapsed = df['Timestamp'] - start

seconds = elapsed.dt.total_seconds()
minutes = seconds / 60

plt.figure(figsize=(10, 5))
plt.plot(minutes, df['Temperature (C)'])

plt.title('Ambient temperature as a function of time')
plt.xlabel('Time Elapsed (min)')
plt.ylabel('Ambient Temperature (°C)')
plt.xticks(rotation=45) # Rotates x-axis labels so they don't overlap
plt.grid(True)

plt.tight_layout()
plt.savefig('temperaturevstime.png')
plt.show()