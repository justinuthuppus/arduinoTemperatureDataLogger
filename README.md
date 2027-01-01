# Arduino Temperature Data Logger
**Purpose:**
This is a device I built that pairs a thermistor in a voltage divider configuration to calculate the ambient temperature of its surroundings. I recorded a 30 minute stream of ambient temperature data with 360 recordings of temperature in the room with a device with a calculated worst-case error of +0.90/−0.59°C and an estimated limit of ±1.5°C.

**System Breakdown:**
Essentially, the voltage of the middle branch of the voltage divider is transferred as an analog input into an ATmega2560 board where it is digitized, converted into a thermistor resistance, run through the Steinhart-Hart equation which calculates a temperature from the thermistor resistance.

## **Plot of Experimental Data:**
![This is a plot of experimentally collected temperature data as a function of time.](Implementation/Software/Data/TemperaturevsTime.png)

**Plot Breakdown:**
We see that in the plot above that the measurements vary in steps of ~.09°C. This matches the exact calculated variation according to error for the ADC at temperatures near 25°C. But we still see that over the 30 minutes, the temperature increases gradually. This is not noise!

## **How the aTDL works:**

The thermistor is a component that changes resistance as a response to a change in temperature. So the thermistor I used in this device is an NTC thermistor or a negative temperature coefficient thermistor. These are special types of thermistors where its resistance actually decreases in response to an increase in surrounding temperature. This thermistor is put in series with a fixed resistance to form a voltage divider configuration. This configuration enables us to provide an analog input of voltage left over for the thermistor to the ATmega2560 board. This voltage can then be used to reverse calculate for an unknown thermistor resistance at a given time. This thermistor resistance is what we then need to solve for the temperature at which the thermistor takes on this specific resistance. This is done using the Steinhart-Hart equation. 

Check through the research files for more indepth explanations please!

## **Circuit Configuration:**
![This is a photo of the circuit!](Research/Implementation%20Research/Circuit/Circuit.png)

## **Circuit Description:**
The 5V pin from the Arduino is connected to the red power rail. The GND pin is connected to the blue power rail. I chose the second GND pin the one furthest from the 5V. Next we have a red jumper wire from the red power rail to e5. The 10k resistors first lead is connected to c5, and its second lead is connected to c12. The thermistors first lead is connected to b12 and a yellow jumper wire from A0 to a12 is connected. The thermistors second lead is connected to b15. A black jumper wire is connected from the ground power rail to e15. 5V → 10 kΩ resistor → A0 → thermistor → GND is the path of the whole circuit.

![Schematic of the thermistor voltage divider connected to A0](Pre-Implementation/KiCadDesign/schematic.png)

[View the full schematic (PDF)](Pre-Implementation/KiCadDesign/KiCadDesign.pdf)

## **Specifications:**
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

## **Error Budget:**
| Error source                                  | Effect on reading | Maximum error |
| --------------------------------------------- | ----------------- | ------------- |
| Thermistor self-heating                       | Reads high only   | +0.31°C       |
| Thermistor resistance tolerance (±1%)         | Either way        | ±0.24°C       |
| Fixed resistor tolerance (±1%)                | Either way        | ±0.24°C       |
| ADC resolution (one step)                     | Either way        | ±0.11°C       |
| Steinhart-Hart fit                            | Either way        | ±0.001°C      |
| **Calculated worst case**                     |                   | **+0.90 / −0.59°C** |
| Thermistor B-value tolerance (±1%)            | Either way        | Not calculated |
| ADC inaccuracy beyond one step                | Either way        | Not calculated |
| **Estimated limit, with room for the above**  |                   | **±1.5°C**    |

**Errors Explained:**
These are the main sources of errors I identified in the temperature reading. I calculated some of them and skipped others. I skipped the Beta because I didn't use the beta equation in my model, but technically the error still is present in the model because the beta value is a physical property of my thermistor that I didn't calculate the tolerance for. But the range for my maximum total error accounts for any potential beta error. I didn't calculate the ADC inaccuracy because the ±1.5°C accounts for it.

**Why are the hot and cold errors different?**
The hot errors include errors that overestimate the temperatures, all of the plus-minus errors fit into this and biases or errors that only add to uncertainty also contribute to this. Biases are excluded from the cold total error because those errors don't have a negative temperature contribution.

**Why I chose a ±1.5°C when I calculated errors that were less than that?** I wanted to have a clear specification that my project would be reasonably held to. The ±1.5°C sits comfortably above the total hot error which is the greatest source of error. Also my greatest hot error is calculated from the maximum error values from the different error sources across the entire temperature range, 15°C to 40°C.

## **How to Run it:**
Running this project on your own side will be a little complicated because not only will you need the software, but also you will need to build the circuit to match my configuration or you might need to modify the firmware. 
1. Follow the KiCad Schematic in Pre-Implementation/KiCadDesign/KiCadDesign.pdf and build out the circuit on a breadboard
2. Once you have the circuit be sure to plug the analog input pin to A0, and plug in your board to a laptop.
3. Download the arduino code, I use MacOS so windows might have slight differences. You can compile the code, and uncomment the print statements to test it on your own serial monitor. ONLY UNCOMMENT TO TEST, RE-COMMENT THE PREVIOUSLY COMMENTED PRINT STATEMENTS AFTER TESTING!
4. Once the circuit is behaving properly, you can optionally download the Python file that saves the output to a CSV file. You can only use one serial monitor at a time, and you might have to download the libraries my code uses such as pyserial, MatPlotLib, pandas, etc. Be sure to look at the source file. You will have to change the parameters in the code, such as PORT to the port you connected your board to.
5. Once you have the CSV file from your experimental test, you can optionally download the code to graph the results. Be sure to save the test file and run the code while in the directory of the data! You will need to change the name of the data file to be read in the graphing.py code. You need to match the name to the variable defined in the code.      
6. Watch and have fun! You can try validating the temperature of your space with some experimental design steps.

## **What I would do next:**
This project is completed for now but there are extensions I would consider taking. The main one would probably be to experimentally verify the accuracy of the temperature sensor. I would need some kind of temperature recording device that is more accurate than my claim of ±1.5°C so I can verify that my aTDL device records in a reasonable range of the verified temperature.

## **Notes for Myself:**
This project took roughly 25 hours. Getting through the initial research took very long, but I really enjoyed building the circuit. Connecting the microcontroller to my laptop. Working with the Arduino IDE. Writing and compiling C++ code with Arduino functions to program the board for specific functionality. Writing Python software to take Serial Monitor output using pySerial, translate that output and write it into a CSV which then I used another Python program to plot that CSV data using MatPlotLib and pandas. 