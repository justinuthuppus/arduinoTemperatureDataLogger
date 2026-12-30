import serial
import time
from datetime import datetime
import csv
import math

PORT = '/dev/cu.usbmodem2101'
BAUD_RATE = 9600
CSV_FILENAME = f'sensor_data_{datetime.now().strftime("%Y-%m-%d_%H-%M-%S")}.csv'

ser = serial.Serial(PORT, BAUD_RATE, timeout = 1)
time.sleep(2)
print(f"Connected to {PORT} at {BAUD_RATE} baud.")

duration = 60 * 30 # ! Time in seconds, you can multiply by the number of minutes you want!
end_time = time.monotonic() + duration
iteration_counter = 1


with open(CSV_FILENAME, mode='w', newline='') as file:
    writer = csv.writer(file)

    writer.writerow(['Timestamp', 'ADC', 'Temperature (C)'])
    
    while (time.monotonic() < end_time):
        line = ser.readline().decode('utf-8', errors='ignore').strip()


        if line:
            print(f'Iteration: {iteration_counter}')
            try:
                adc, temp = line.split(",")
                adc = float(adc)
                temp = float(temp)

                if (math.isnan(adc) or math.isnan(temp)):
                    raise ValueError
            except:
                continue
            
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            # print(f'{timestamp} -> ADC: {adc}, Temperature: {temp}.') # ! Optional line to see what is being written.


            writer.writerow([timestamp, adc, temp])
            file.flush()
            iteration_counter += 1

print(f"Program done, your data collection ran for {duration // 60} minutes and {duration % 60} seconds!")








