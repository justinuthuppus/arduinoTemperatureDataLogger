## **The Engineering Problem at Hand:**
| Component      | What it does                                  |
| -------------- | --------------------------------------------- |
| Thermistor     | Changes resistance in response to temperature |
| Arduino ADC    | Measures voltage                              |
| Fixed resistor | Provides a known resistance                   |
| Power supply   | Provides electrical potential difference      |
**How can I convert a change in resistance into a predictable change in voltage?**

**Voltage Dividers:**
A **node** is a set of electrically connected points sharing the same electrical potential in an ideal circuit.

**We can change resistance of two series connected resistors and produce a different voltage at the node between them.**

**Voltage Divider Equation Derivation:**
From Ohm's law:
$$
I = \frac{V_{s}}{R_{1} + R_{2}}
$$
Now suppose we want the voltage across the lower resistor.
$$
V_{out} = IR_{2}
$$
Substitute our expression for current:
$$
V_{out} =  (\frac{V_{s}}{R_{1} + R_{2}})R_{2}
$$
This is the **voltage divider equation.**

**Application to aTDL:**
I can use the concept of a voltage divider to calculate the unknown resistance of the thermistor at a given time. If I set a known resistor in series with the thermistor and measure the voltage at the node between the two then I can reverse calculate the resistance of the thermistor at that certain time. Here is the math:

Lets start with Ohm's law:
$$
V = IR
$$
We know that the equivalent resistance of the circuit is:
$$
R_{eq} = R_{upper} + R_{\text{thermistor}}
$$
We can use Ohm's law and the equivalent circuit resistance to calculate current:
$$
I_{circuit} = \frac{V_{source}}{R_{upper} + R_{\text{thermistor}}}
$$
Now that we have the current of the circuit, we want to use the measured voltage at the node and the voltage divider equation to solve for resistance of the thermistor. We know that the measured voltage at the node should be equal to the voltage of the supply minus the voltage of the upper resistor:
$$
V_{\text{arduino}} = V_{s} - R_{upper}(\frac{V_{source}}{R_{upper} + R_{\text{thermistor}}})
$$
We know everything in this equation, except for resistance of the thermistor, so we isolate resistance of the thermistor and get this equation:
$$
R_{\text{thermistor}} = V_{s}\left( -\frac{R_{upper}}{V_{\text{arduino}} - V_{S}}\right) - R_{upper}
$$
Once we have the resistance, we can cross-reference it to what temperature caused it to be at that certain resistance. You can simplify this equation further using a common denominator. The simplified form is:
$$
R_{\text{thermistor}} = R_{upper}\left( \frac{V_{\text{arduino}}}{V_{source} - V_{\text{arduino}}} \right)
$$
WOW I ARRIVED AT THIS BY MYSELF!
