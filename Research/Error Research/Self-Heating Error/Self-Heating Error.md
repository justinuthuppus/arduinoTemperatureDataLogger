**Calculation for Self-Heating Error:**
We have the equation for the self-heating error:
$$
T(R) - T_{0} = \frac{\left( V_{S}\left( \frac{R_{T}}{R_{1} + R_{T}} \right) \right)^2}{R_{T}K} = \Delta T
$$
Solving for the self-heating error at 25°C where the thermistor resistance is 10kΩ, we get that the error is ~0.3125°C.

Next we can make sure that this is the maximum self-heating error in the range 15°C to 40°C inclusively by using the first derivative test.
$$
\Delta T(R_{T}) = \frac{V_{S}^2R_{T}}{K(R_{1}^2 + 2R_{1}R_{T}+R_{T}^2)}$$
We can take the first derivative of this expression and get
$$
\frac{{V_{S}^2KR_{1}^2 + 2V_{S}^2KR_{1}R_{T} + V_{S}^2KR_{T}^2 - 2V_{S}^2KR_{1}R_{T}-2V_{S}^2KR_{T}^2}}{K^2(R_{1}+R_{T})^4}$$
We can cancel like terms and simplify to get the expression for the derivative
$$
\frac{d\Delta T}{dR_{T}} = \frac{KV_{S}^2(R_{1}^2 - R_{T}^2)}{K^2(R_{1}^2+2R_{1}R_{T}+R_{T}^2)^2}
$$
The critical point of this function for our setup occurs at a thermistor resistance of 10kΩ. We can plot the graph in Desmos and be sure that the critical point is a maximum on the parent function. We can see that the derivative is positive before the critical point and negative after. According to the first derivative test, this occurs at a maximum on the original function.

![Plot of the self-heating error derivative](Pasted%20image%2020261231122824.png)

Next I checked the boundaries of my range as well. The thermistor resistance at 15°C is 15.731kΩ. The self-heating error for this is ~0.297°C. The thermistor resistance at 40°C is 5.3146kΩ. The self-heating error for this is ~0.283°C. We can see that the maximum self-heating error in the operating range for my ambient temperature sensor is 0.3125°C which occurs at 25°C.

K is the dissipation coefficient which physically describes the amount of heat in power the thermistor needs to give off to stay 1°C higher than the ambient air temperature. For our thermistor
$$
K \geq 2\frac{mW}{\degree C}
$$
so if the real K is higher than 2, then that means it takes more power than 2 mW to stay 1°C higher than the ambient temperature. If power stays constant and the K is greater, the self heating temperature increase will be less
$$
\Delta T = \frac{P}{K}
$$
so if K is greater, then the self-heating error should be less. Therefore we can determine that 0.3125°C is an upper limit on the self-heating error.

Self-heating error can never make the temperature reading too low. This means it is classified as a **bias.** This is because when calculating self-heating error, we see that the equation only contains physical quantities that cannot be negative. Therefore we can never have a negative self-heating error.

**So the maximum self-heating error we derived was 0.3125°C.**
