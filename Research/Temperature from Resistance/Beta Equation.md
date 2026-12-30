We've derived a relationship to determine the resistance of the thermistor.
$$
R_{T} = \frac{R_{1}}{\left( \frac{2^n}{D}  - 1\right)}
$$
For our particular configuration in a more simplified form:
$$
R_{T} = 10,000\frac{D}{1024 - D}
$$
**How do we convert an electrical resistance into temperature?**

All temperatures must be converted to Kelvin, the absolute temperature scale. Consider an expression for resistance that involves 1/T. At the temperature 0°C, the resistance would be undefined, but we know that the thermistor has a known resistance at 0°C.

**All temperatures within the thermistor Beta equation must be expressed in Kelvin.**

**A common approximation of NTC Thermistor Behavior is:**
$$
R(T) = R_{0}e^{\beta( \frac{1}{T} -  \frac{1}{T_{0}})}
$$
$$
R(T) \text{ is resistance at an arbitrary temperature.} \newline
R_{0} \text{ is known resistance at the reference temperature.} \newline
T \text{ is thermistor temperature.} \newline
T_{0} \text{ is the reference temperature.} \newline
\beta \text{ is the thermistors beta coefficient.} \newline
e \text{ is Euler's number.}
$$
The Beta Coefficient can be calculated using this equation:
$$
\beta= \frac{\ln(R_a/R_b)} {\frac{1}{T_a}-\frac{1}{T_b}}
$$
Specific to this project:
$$
R(T)=10,000e^{3950\left(\frac{1}{T}-\frac{1}{298.15}\right)}
$$

