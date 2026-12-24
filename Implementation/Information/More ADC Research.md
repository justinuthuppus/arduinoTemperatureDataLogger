**Part A:**
1\. What is the difference between an analog and digital signal?
An analog signal is a continuous signal. Digital signals are discrete, meaning they take on finite values. 
2\. What is an ADC?
An ADC is an analog to digital converter. It takes an analog value, undergoes sampling and quantization and represents it as a digital value.
3\. What is sampling?
Sampling is discretizing the time axis. Meaning separating certain time values to represent time intervals.
4\. What is quantization?
Quantization is discretizing the amplitude. Splitting apart amplitudes according to a valid digital representation.
5\. What does ADC resolution mean?
It is the number of bits that the digital representation has.
6\. What is a reference voltage?
It is a voltage that is used to compare the input voltage to. Voltage exists only as a difference.
7\. What is quantization error?
Representing an analog amplitude as a digital representation will require some conversion of continuous infinite values to discrete values. This will be cut off when discretized.

**Part B:**
1\. What is the resolution of the Mega's ADC?
10 bits.
2\. How many distinct digital values can it produce?
1024 distinct values.
3\. What is its default reference voltage?
5V
4\. What is the smallest nominal voltage increment it can distinguish?
5 / 1024 = 4.883mV
5\. What does analogRead() return?
An integer of the measured voltage from a pin.
6\. Does an analog input pin require pinMode() configuration before reading it?
No it does not.
7\. What is the approximate execution time of an analogRead() operation?
It takes approximately 100 - 112 microseconds to execute.