void setup() {
  Serial.begin(9600); // This is to set the Baud of the board. Be sure to set your Serial Monitor to this as well.
}

// Constants Declaration:
const int fixed_resistor_resistance = 10000;


// This function converts the raw digital voltage read into pin A0 back into an approximate analog voltage.
float ADCtoVoltage(int rawDigitalVoltage, int resolution) {
  float approximateVoltage = (rawDigitalVoltage * 5) / pow(2, resolution);

  return approximateVoltage;
}

// This function uses the read ADC value from pinA0 to calculate thermistor Resistance.
float thermistorResistance(int fixedResistance, float rawADCVoltage, int Resolution) {
  return (fixedResistance / ((pow(2, Resolution) / rawADCVoltage) - 1));
}

// This function uses the Steinhart-Hart equation for my specific thermistor to calculate the temperature from the calculated thermistor Resistance.
float thermistorResistanceToTemperature(float A, float B, float C, float R) {
  return (1 / (A + (B * log(R)) + (C * pow(log(R), 3)))) - 273.15;
}

float celsiusTofahrenheit(float temperatureInCelsius) {
  return (temperatureInCelsius * (9.0 / 5.0) + 32);
}


void loop() {
  // This section takes in the voltage reading from the node between the fixed resistor and the thermistor.
  // This voltage is already converted through an ADC.
  int rawADCValue = analogRead(A0);

  // This line will turn the ADC recorded voltage back into a voltage reading.
  float Voltage_A0 = ADCtoVoltage(rawADCValue, 10);
  
  // This line will turn that approximate voltage reading into a current thermistor resistance reading WITHOUT using the calculated voltage.
  float currentThermistorResistance = thermistorResistance(fixed_resistor_resistance, rawADCValue, 10);
  
  // This line will use the Steinhart-Hart equation to convert that thermistor resistance into a current temperature reading of the room.
  float currentRoomTemperature = thermistorResistanceToTemperature(0.0011425060442410624, 0.0002323044453210219, .00000009203360200189407, currentThermistorResistance);

  // This line takes the currentRoomTemperature in Celsius and converts it to freedom units.
  float temperatureInFreedomUnits = celsiusTofahrenheit(currentRoomTemperature);

  // This section prints the experimental values in the specified format.
  // Serial.print("ADC: ");
  // Serial.print(rawADCValue);
  // Serial.print(" | ");
  // Serial.print("Voltage A0: ");
  // Serial.print(Voltage_A0, 3);
  // Serial.print(" V | ");
  // Serial.print("Current Thermistor Resistance: ");
  // Serial.print(currentThermistorResistance, 2);
  // Serial.print(" Ohms | ");
  // Serial.print("Current Room Temperature (F): ");
  // Serial.print(temperatureInFreedomUnits, 2);
  // Serial.print(" degrees fahrenheit | ");
  // Serial.print("Current Room Temperature (C): ");
  Serial.print(rawADCValue);
  Serial.print(",");
  Serial.print(currentRoomTemperature, 2);
  Serial.println();
  // Serial.print(" degrees celsius.");
  // Serial.println();

  // Sampling interval once every 5 seconds.
  delay(5000);
}

