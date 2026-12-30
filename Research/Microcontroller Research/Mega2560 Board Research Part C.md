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

### **Part C:**
1\. What is the difference between an Arduino development board and its microcontroller?
The Microcontroller Unit (MCU) to the development board is like the brain to your head analogy wise. The microcontroller is simply one of the components on the board. The board usually has other supporting hardware to incorporate more functionality. The IDE is also different, for the Arduino IDE they have abstracted a lot of functionalities with libraries. In C you need to define more functionality with code.

2\. Which microcontroller does the Mega 2560 use?
The board uses the ATmega2560 microcontroller.

3\. What is its operating voltage?
The operating voltage is 5V.

4\. What is an analog input pin?
Analog signals are continuous signals. Analog input pins take in analog inputs and can use that input in the program for some sort of functionality. I watched a video and the guy hooked up a potentiometer to the board and it took in voltage as an analog input. The voltage ranged from 0 to 1023. He divided the voltage input by 4 and used that for the brightness of a LED when he turned the potentiometer to make the LED change brightness with the turn of the potentiometer.

5\. What electrical quantity does an analog input measure?
I'm not really sure what this question is asking. It can measure any analog input that can be measured. Common ones are voltage and current?

6\. What is an analog-to-digital converter?
An ADC transfers analog information in electrical form into digital data. It takes a continuous analog input signal and converts it into a binary signal. The ADC will be part of the board. The data is sampled at intervals by the instrument, it follows the Nyquist Theorem.

Nyquist Theorem: To avoid loss of info, the sampling rate must be at least double the highest frequency component in the analog signal being sampled.

The one on the Arduino is probably a successive approximation ADC. **The thermistor will output a changing electrical resistance based on temperature.**

7\. How many bits of resolution does this board's ADC provide?
The resolution of a converter indicates the number of different discrete digital values that can be converted to by the analog signal. It looks like the board contains 10 bits of resolution. Like 0 - 1023 can be represented with those 10 bits in decimal?

8\. What numerical values can it return?
I think between 0 and 1023?

9\. What determines the relationship between the physical input and the returned numerical value?
I couldn't really find an answer for this. I just read an AI overview but I'll leave it at my answer before I read it. The code determines the relationship between what you input and then what you return. Also the ADC. 

10\. What are the allowable input voltage limits?
At least for the Vin pin, no more than 12V. I couldn't really find anything else.

11\. How can the board be powered through USB?
You plug the USB-A connection into a laptop and the USB-B into the board to the connection port. It will power the board with 5V.

12\. How does the board communicate with the computer?
Using an IDE? I guess I didn't know USB is something you can "speak" in. I learned the board doesn't speak in USB it uses some TTL or something. I got this info from AI overview so I'll treat it as I couldn't find a source so I don't have a good answer.

### **Citations:**
“Analog-to-Digital Converter.” Wikipedia, Wikimedia Foundation, 12 Dec. 2026, en.wikipedia.org/wiki/Analog-to-digital_converter. 

“First Look 2560.” _ELEGOO Wiki_, wiki.elegoo.com/en/oshw-getting-started-&-kits/first-look-2560. Accessed 21 Dec. 2026.
