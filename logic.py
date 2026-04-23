def convert_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

temp = float(input("Celsius dalo: "))
print(f"{temp}°C is equal to {convert_to_fahrenheit(temp)}°F")