**Calculation for the Fixed Resistor Error:**
My 10kΩ resistor has a 5 band code. The first band is **brown**, the next two are **black**, the fourth is **red** and the fifth is **brown.** Using the ELEGOO specific documentation my resistor is a 100 x 100 ohm resistor with a tolerance of 1%. So 10kΩ ± 1%. This means that the error in the fixed resistance is:
$$
\delta R_{1} = 100\ohm
$$
So using the error formula we can get the error in thermistor resistance:
$$
\delta R_T \approx \left|\frac{\partial R_T}{\partial R_1}\right|\delta R_1 =  (\frac{D}{1024 - D})(\delta R_{1})$$
We can rewrite the uncertainty equation in terms of fixed resistance and thermistor resistance by solving the original equation for an expression we can substitute.
$$
\frac{R_T}{R_{1}} = \frac{D}{1024 - D}
$$
We can substitute this expression into the error equation and obtain:
$$
\delta R_{T} = \frac{R_{T}}{R_{1}}\delta R_{1}
$$
We can then rearrange to see that the percentage error of the thermistor's resistance is the exact same as the percentage error of the fixed resistor's resistance:
$$
\frac{\delta R_{T}}{R_{T}} = \frac{\delta R_{1}}{R_{1}}$$
Now we could determine the temperature error that would occur near 25°C by seeing the resistance change that accompanies a 1°C change. 25°C to 26°C changes resistance by about 429Ω/°C so 
$$
\frac{100Ω}{429\frac{\Omega}{\degree C}} \approx 0.23°C
$$
We can do this at 15°C and 40°C as well. The resistances change approximately 715Ω from 15°C to 16°C and 220Ω from 39°C to 40°C.
$$
\frac{15.7317k\Omega  \times .01}{715\frac{\Omega}{\degree C}} \approx 0.2200°C
$$
$$
\frac{5.3146k\Omega \times .01}{220\frac{\Omega}{\degree C}} \approx 0.2416°C
$$

We see that the maximum error occurs at 40°C. The maximum temperature error that comes from the fixed resistor is 0.2416°C. 

So the logger makes it read hot or higher than the actual temperature. Say we have a 10kohm resistor whose real resistance is 10,100. Then the resistance of the thermistor from the voltage divider will be less than if it were actually 10,000. We know the thermistor is an NTC resistor so as the temperature is higher, the resistance decreases. So a thermistor resistance that is calculated to be less implies that the Steinhart-Hart model will return a predicted temperature that is higher. If we had it actually as 9,900 ohms, then the logger would actually read cold. This is why this is a plus-minus error and not a bias.

**The maximum error from the fixed resistor is 0.2416°C.**
