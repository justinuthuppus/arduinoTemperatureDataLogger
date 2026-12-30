| Parameter                  | Selected value |
| -------------------------- | -------------- |
| Microcontroller            | ATmega2560     |
| Supply voltage             | 5 V nominal    |
| Fixed resistor             | 10 kΩ          |
| Thermistor                 | 10 kΩ NTC      |
| Analog input               | A0             |
| Expected measurement range | 15–40°C        |

**1. The Fundamental Problem:**
Analog measurements are continuous but a computer represents data in discrete binary. Therefore we need to convert analog measurements into a finite number of digital values. This is where we can use an analog-to-digital converter.

An ADC takes an analog electrical input and produces a digital numerical representation of that input.

The functionality is split into two distinct processes:
1\. Sampling: Discretizing time.
2\. Quantization: Discretizing amplitude.

**2. Sampling:**
This the process of picking the interval between measurements. 

**2.1 Sampling Period:**
The time between consecutive measurements is called the sampling period.
$$
T_{s} = \text{Time Between Samples}
$$
For this project:
$$
T_{s} = 5 \sec
$$
**2.2 Sampling Frequency:**
The number of measurements obtained per second is called the sampling frequency.
$$
f_{s} = \frac{1}{T_{s}}
$$
Specific to this project:
$$
f_{s} = 1 / 5 = 0.2 \text{ Hz}
$$
**2.3 Number of Samples:**
For a fixed recording duration, with uniform sampling, counting the starting sample and excluding the endpoint:
$$
N = f_{s}T_{duration}
$$
For a 30-minute experiment:
$$
N = (0.2 \text{ Hz})(1800 \sec) = 360 \text{ Measurements}
$$
**3. Quantization:**
Quantization determines which discrete numerical value represents the measured amplitude.

**3.1 Binary Resolution:**
For an n-bit ADC:
$$
\text{Number of Codes = } 2^n 
$$
$$
\text{Maximum Code = } 2^n - 1
$$
**4. Reference Voltage and Resolution:**
An ADC requires a reference against which to compare its input voltage. We call this the reference voltage.
The nominal voltage represented by one ADC increment is:
$$
LSB = \frac{V_{ref}}{2^n}
$$
LSB stands for least significant bit.

**5. Your Arduino's ADC:**
Your ATMega2560 contains a 10-bit ADC.
Using a nominal 5V reference:
$$
LSB = \frac{5}{2^{10}} = 4.8828 \text{ mV}
$$
The digital output is approximately proportional to the ratio between the input voltage and the reference voltage.
$$
D \approx \frac{V_{in}}{V_{ref}}2^n
$$
**6. Equations:**
### **Equation 1 — Voltage divider**
$$
V_{A0}=V_s\frac{R_T}{R_1+R_T} 
$$
### **Equation 2 — Analog-to-digital conversion**
$$
D\approx\frac{V_{A0}}{V_{\text{ref}}}2^n
$$
### **Equation 3 — Resistance recovery**
$$
R_T=R_1\frac{V_{A0}}{V_s-V_{A0}}
$$
