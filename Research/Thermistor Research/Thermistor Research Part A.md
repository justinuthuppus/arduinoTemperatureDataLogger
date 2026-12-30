### Rules for this research session
- Use Google or another conventional search engine.
- Consult at least three distinct sources.
- Include at least one primary technical source.
- Record the URLs and relevant datasheet sections.
- **Avoid AI-generated search summaries.**
- **Avoid complete Arduino temperature logger tutorials.**
- Don't copy entire paragraphs into your documentation.
- Don't search for a complete implementation.
- Don't generate or download project code.

### **Part A:**
1\. What is a thermistor?
A thermistor is a semiconductor that changes its resistance which different temperatures. The varying resistance with temperature allows it to be used as a temperature sensor.

2\. What materials are thermistors commonly constructed from?
Thermistors are semiconductors so I assume with semiconductor materials. I see that they are generally produced using powdered metal oxides. NTC thermistors are manufactured from oxides of the iron group of metals: e.g. chromium, manganese, cobalt, iron and nickel.

3\. What is the difference between NTC and PTC thermistors?
NTC thermistors or negative temperature coefficient thermistors are thermistors where higher temperatures lower resistance. PTC thermistors or positive temperature coefficient thermistors are thermistors where higher temperatures increase resistance.

4\. Why can resistance decrease when temperature increases?
NTC thermistors work because raising the temperature of a semiconductor increases the number of active charge carriers by promoting them into the conduction band. The more charge carriers that are available, the more current a material can conduct.

5\. What does it mean when a thermistor is advertised as 10kΩ?
It means its nominal resistance is 10 kilo-ohms at a standard reference temperature. This standard reference temperature is usually 25 degrees Celsius. I had to use AI overview for this because I couldn't synthesize this information from anywhere.

6\. What is the significance of a thermistor's beta coefficient?
NTC thermistors create a non-linear relationship between temperature and resistance. It indicates the shape of the curve of the relationship between temperature and resistance for a thermistor. The beta is not an accurate way to calculate the curve between the two variables, the Steinhart and Hart method is said to work better.

7\. Is the relationship between resistance and temperature linear?
Over large changes in temperature you might need to calibrate your resistance reading, but over small changes in temperature, if you use the right semiconductor, the resistance of the material is about linearly proportional to the temperature. Another source I found showed a graph and said that thermistors are non-linear.

8\. What is thermistor self-heating, and why might it matter in this project?
Current running through a resistor will already generate heat to begin with. This will create a difference in temperature between the environment and the thermistor if it is being used to measure the temperature of the environment. This will matter in the project because I am trying to measure the ambient temperature in the room. The self-heating phenomenon will make my readings unreliable if not accounted for. 

Extra information found:
I found that I can solve for the ambient temperature. Starting with Power is equal to the product of Voltage and Current. All of the power input to the thermistor will be transferred into heat energy. This can be represented by the relationship 
$$
{P_{E} = IV}
$$
$$
{P_{T} = K(T(R) - T_{0})}, \text{where K is the dissipation constant, and } T_{0} \text{ is the ambient temperature.}
$$
If the voltage across the thermistor were fixed, then we'd get
$$
I = \frac{V}{R}
$$
We can solve for the ambient temperature as a function of resistance
$$
T(R) - \frac{V^2}{RK} = T_{0}
$$
The dissipation constant is a specification that should be provided for the thermistor.


### **Citations:**
“NTC Thermistor Beta.” _Ametherm_, 27 Sept. 2018, www.ametherm.com/thermistor/ntc-thermistor-beta.

“Thermistor Basics.” _Wavelength Electronics_, Wavelength Electronics, 11 Feb. 2020, www.teamwavelength.com/thermistor-basics/?srsltid=AY6E961Zq482gr3XUIzRl78c27nqQFZBG5Q2STe2KqUhP0nb4axerJ4b.

“Thermistor.” _Wikipedia_, Wikimedia Foundation, 16 Oct. 2026, en.wikipedia.org/wiki/Thermistor.

