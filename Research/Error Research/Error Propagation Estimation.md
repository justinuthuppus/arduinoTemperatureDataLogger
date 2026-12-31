There are 5 main sources of error in our temperature reading. These are those errors listed in the order I assume to be most appreciable to negligible before calculations.
1. Self-Heating 
2. Fixed Resistor Tolerance
3. Thermistor Resistance Tolerance
4. ADC error
5. Steinhart-Hart Model Max Error

**Maximum Self-Heating Error:** 0.3125°C
**Maximum Fixed Resistor Error:** ± 0.2416°C
**Maximum Thermistor Error:** ± 0.2429°C
**Maximum ADC Error:** ± 0.107°C.
**Steinhart-Hart Model Max Error:** 0.0008°C

**Worst Case Hot Error: .9048°C**
**Worst Case Cold Error: .5923°C**

So the accuracy of the temperature logger is roughly at max 1.5°C.

Sources of error that are not included
- Potential Board ADC error
- The Beta Value error

These will add appreciable error but the accuracy of the temperature logger should still be within 1.5°C of the actual ambient temperature.