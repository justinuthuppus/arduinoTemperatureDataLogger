### **Part D:**
1\. How your proposed system would measure temperature?
My method would be to first calculate resistance. Then use the Steinhart-Hart equation:
$$
\frac{1}{T} = A + B \ln(R) + C [\ln(R)]^3

$$
where you plug in the R you found to solve for T. You need to get resistance somehow. And then you need to find the coefficients as well for this equation.

2\. What physical property changes with temperature?
The physical property that changes with temperature is resistance. As the temperature increases, the resistance decreases for this NTC thermistor.

3\. How does that change becomes observable to the microcontroller?
I don't really understand or it hasn't really clicked how I'm supposed to go about the lab. I think the way I can measure the resistance has something to do with sending an analog voltage and/or analog current signal to the Arduino board and doing some math with it.

4\. What electrical quantity you intend to measure?
I intend to measure resistance so I can plug it into the Steinhart-Hart equation and solve for temperature.

5\. I need the coefficients of the Steinhart-Hart equation for this thermistor and resistance at a certain point in time?

