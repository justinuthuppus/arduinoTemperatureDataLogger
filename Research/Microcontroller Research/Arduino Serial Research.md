1\. What does Serial.begin() do?
It sets the data rate in bits per second (baud) for serial transmission. It has an optional second argument which configures the data, parity, and stop bits. The **default** is 8 data bits, no parity, and one stop bit.

2\. What is the difference between Serial.print() and Serial.println()?
Serial.print() prints data to the serial port as human-readable ASCII text. A second optional argument in Serial.print() allows you to print the data in whatever representation you define it as using the second argument. Serial.println() prints the data to the serial port but adds a newline character at the end. Has the same functionality as Serial.print() for the rest.

3\. What is the Serial Monitor?
It's basically like an output terminal where you can probably see the data the connected serial pins are outputting.

4\. What happens if the Serial Monitor and the Arduino use different baud rates?
I'd assume that somewhere along the data transfer there would be a bottleneck. Either the data isn't getting transmitted fast enough for each serial monitor loading or the data is loaded too fast for the serial monitor to display each point.

5\. What does Serial.available() return?
It gets the number of bytes from the serial port available for reading. This refers to the data which has already been received and is currently stored in the serial receive buffer which holds (64 bytes). The function returns the amount of bytes available to read.

6\. What is the difference between transmitting an integer as ASCII text and transmitting its raw binary representation?
As an ASCII text representation it will be human readable. For ASCII form it will probably use Serial.print() with no second parameter. For the binary representation it will need the second parameter as BIN. It will probably also take a different number of bits. I think the binary is 1 byte, I'm not sure about the ASCII representation.

