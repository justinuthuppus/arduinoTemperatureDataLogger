Welcome! This will be my running documentation for my temperature data logger project!

**1\. Engineering Project Statement**
- You want to know how the temperature in a room changes throughout the day.
- Measure ambient temperature at regular time intervals.
- Send measurements to a computer.
- Store the measurements for later analysis.
- Produce a graph of temperature over time.

**2\. System Requirements**

| Requirement                 | Specification           | Requirement Met?                                     |
| --------------------------- | ----------------------- | ---------------------------------------------------- |
| Measured quantity           | Ambient temperature     | Yes                                                  |
| Measurement unit            | Degrees Celsius         | Yes                                                  |
| Operating range             | 15–40°C                 | Has capability calculations wise, not tested though. |
| Sampling interval           | 5 seconds               | Yes                                                  |
| Minimum recording duration  | 30 minutes              | Yes                                                  |
| Expected measurements       | 360                     | Yes                                                  |
| Communication               | USB serial              | Yes                                                  |
| Data storage                | CSV                     | Yes                                                  |
| Visualization               | Temperature versus time | Yes                                                  |
| Provisional accuracy target | ±1.5°C                  | Yes, but not validated experimentally                |
| Power source                | USB                     | Yes                                                  |
|                             |                         |                                                      |

**3\. Project Components**
- ELEGOO Mega 2560 microcontroller board
- Thermistor which is a temperature-sensitive resistor.
- DHT11 a digital temperature and humidity sensor.
- Resistors
- Breadboard
- Jumper wires
- USB Cable
- LEDs as optional status indicators
- LCD1602 as an optional temperature display.

**Independent System Decomposition:**
**Hardware:**
1\. How do you think a thermistor measures temperature?
I think that however it does measure temperature it has something to do with energy. You can calculate voltage with V = IR. Then after you have voltage, maybe find a way to get electric potential energy like U = qV. Then you can probably use the law of thermodynamics thats like U = Q + W, Q being heat. Then some heat conversion into temperature? I don't know to be honest, its probably simpler like plotting known currents with temperatures based off experimental results before.

2\. What physical or electrical property of a thermistor might change with temperature?
Probably resistance. The warmer a temperature, the more resistance probably and the more resistance the less current that flows through the resistor. You can see this with V = IR; solving for I = V / R. If T increases, R increases, and I decreases.

3\. Can an Arduino directly measure resistance. Why or why not?
To be honest I have no idea. I don't think it can directly measure resistance because resistance is a physical property. Resistance is \[(Resistivity * Length) / Cross-Sectional Area\]. 

4\. How might we communicate a change in resistance to the Arduino? 
I think a difference in current can be taken as a predictable change in resistance. So changing current to the Arduino will communicate a change in resistance. 

5\. I like the sensor I think and I also like the LCD screen to be able to quickly read the temperature. I might need to consider some sort of voltage source right like a battery? I have a 9V one and a Power supply unit or something in the kit. I'm not really sure what else I need.

**Embedded Software:**
6\. What responsibilities should the program running the Arduino have?
The program on the Arduino needs to record the temperature into some sort of write every 5 seconds. This needs to be saved or live written onto a file on my computer. I think that might be it. If resistance or something needs to be calculated because the Arduino can't directly measure resistance then it needs to do the calculation in the program.

7\. How might we ensure that measurements occur every five seconds?
I'm not sure, is there some kind of timer function in the code or some module we can import like time in Python?

8\. How could the Arduino communicate measurements to your computer?
Maybe the USB cable I'm not sure. I have a mac. I have no idea, maybe WiFi? I know that ESP32s have WiFi or something.

**Computer Software:**
9\. What responsibilities should the Python program have?
Well I know how to read files in Python more than I do in C++ so probably reading the CSV files. Doing any calculations. I can also use MatPlotlib to plot a chart of temperature vs. Time. 

10\. What information should each row of your CSV file contain?
Timestamp in seconds:milliseconds and temperature reading in Celsius.

11\. How would I know if a measurement was missing?
I guess when I loop through the data in python after parsing it into a list, I would need to scan for any empty entries or something. Try-Except block maybe? Ideally I'd like to do everything I mentioned for Python in C++, but actually if it is better to do in Python then I don't mind.

**Experimental Validation:**
12\. How would you determine whether your temperature readings are reasonable?
Well, I have a heater in my room that I can set the temperature to in Fahrenheit. So I assume that if I leave the heater on at a specific temperature hotter than my room temperature then it should eventually approach that temperature and I will know that I am reading the right temperature.

13\. How could you distinguish measurement noise from an actual temperature change?
I assume the temperature change will follow some sort of mathematical law or model. Like for example, Newton's law of cooling. The trends should follow a general pattern and anything outside that pattern is probably noise.

14\. What are 5 possible ways the system could fail?
1\. Running out of battery power. 2\. Directing the wrong voltage to the microcontroller. 3\. Loose wire or pin connection. 4\. Current short circuit. 5\. Faulty thermistor.

| What I need to learn | How I could investigate it                                                                         |
| -------------------- | -------------------------------------------------------------------------------------------------- |
| Wiring               | How to wire a Mega 2560 board                                                                      |
| Resistances          | What resistance resistors should I use?                                                            |
| Battery Connection   | How do I use a PSU to route a specific amount of voltage from a 9V battery into a Mega 2560 board? |
| USB Connection       | How does a USB cord that connects to my board connect to my MacBook?                               |
| Arduino Software     | How do I write the code for a board on an Arduino IDE and program the device?                      |
