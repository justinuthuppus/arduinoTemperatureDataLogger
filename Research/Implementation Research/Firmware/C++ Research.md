**Part A:**
1\. How does integer division work in C++ compared to floating-point division?
When you divide 2 integers the result will be an integer. If you want a decimal result from your division use floats or doubles in your division.

2\. How does implicit type conversion work in C++?
An implicit type conversion happens whenever the data used in the program needs to be changed to a certain type of data because of some functionality. Whether that be using an operation between the two pieces of data or etc. 

3\. How does explicit type casting work in C++?
Explicit type casting involves converting a value from one data type to another by the means of an explicit instruction in the program. It requires the programmer to specify the type they want to convert to. This is really important when converting between incompatible data types.

4\. Explain the `float` and `double` types on the ATmega2560.
On the Arduino ATmega2560, float and double types are identical 32 bit data types. Both are signed types, meaning they have a bit for signage. There is no difference between the two types on the board but on computers doubles are generally 64 bits.

5\.What is difference between `const` and ordinary variables?
Specifically const variables are objects whose data can only be read and used in calculations. They cannot be modified once declared. Ordinary variables can be rewritten or modified. const variables also probably cannot be type casted because they can't be modified.

6\. How do you specify decimal precision using the `Serial.print()` function on the Arduino?
The second optional parameter can specify the number of decimals you want to print out. Format: `Serial.print(value, decimal_places);` or `Serial.println(value, decimal_places)`.
