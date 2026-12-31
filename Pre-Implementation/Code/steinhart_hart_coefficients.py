import numpy as np

# TODO Part A:
# ? Function to convert temperature in Celsius to Kelvin
def celsius_to_kelvin(temperature):
    return temperature + 273.15

# ? Function to print the resistance where the error occurs:
def max_error_properties(data):
    max_error_entry = 0
    max_error_temperature = 0
    sum = 0
    for entry in data:
        if entry[2] > max_error_entry:
            max_error_entry = entry[2]
            max_error_temperature = entry[0]
        sum += entry[2]
    
    mean_error = sum / len(data)
        
    
    return max_error_entry, max_error_temperature, mean_error

# ! Temperatures:
# T1 is the lower bound of my specified operating range. 
# T2 is the temperature of the nominal resistance of the thermistor.
# T3 is the upper bound of my specified operating range.
temperature1 = 15
temperature2 = 25
temperature3 = 40

# ! Corresponding Thermistor Resistances:
R1 = 15.7317e3
R2 = 10.0000e3
R3 = 5.3146e3

# * Conversions
T1 = celsius_to_kelvin(temperature1)
T2 = celsius_to_kelvin(temperature2)
T3 = celsius_to_kelvin(temperature3)

# TODO Part B:
M = np.array(
    [[1, np.log(R1), np.log(R1) ** 3],
    [1, np.log(R2), np.log(R2) ** 3], 
    [1, np.log(R3), np.log(R3) ** 3]]
)

b = np.array([
    [1/T1], 
    [1/T2], 
    [1/T3]
])

x = np.linalg.solve(M, b)

# ! Steinhart-Hart Coefficient Assignments:
A = x[0][0]
B = x[1][0]
C = x[2][0]

def SteinhartHartTemperatureCalculationCelsius(A, B, C, R):
    return (1 / (A + (B * np.log(R)) + (C * np.log(R) ** 3))) - 273.15

# * Independent Verification:
data = np.loadtxt("TvsR.csv", delimiter=',', skiprows=1)

approximations = []

# ! Automated calculation.
for index, entry in enumerate(data):
    actual_temp = entry[0]
    resistance_at_temp = entry[1]

    if (actual_temp in (15, 25, 40)):
        continue

    calculated_temp = SteinhartHartTemperatureCalculationCelsius(A, B, C, resistance_at_temp)
    approximations.append([actual_temp, calculated_temp, abs(actual_temp - calculated_temp)])


# for approximation in approximations:
#     print(approximation[0], round(approximation[1]), approximation[2])


# ! Max Error and the temperature at which it occurs for our model:
max_error, max_error_temperature, mean_error = max_error_properties(approximations)
print(f'The max error in our model is {max_error} degrees celsius, and it occurs when trying to estimate the temperature at {max_error_temperature} degrees celsius.')
print(f'The mean absolute error is {mean_error} degrees celsius.')
print(f'The Steinhart-Hart Coefficients are A = {A}, B = {B}, and C = {C}.')

print(SteinhartHartTemperatureCalculationCelsius(A, B, C, 15793.451))


