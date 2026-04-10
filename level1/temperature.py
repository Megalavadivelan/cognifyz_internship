def temp(temperature,unit):
    if unit == "celsius":
        return (temperature * 9/5) + 32
    elif unit == "fahrenheit":
        return (temperature - 32) * 5/9
    else:
        return None
temperature_value = float(input("Enter the temperature:"))
unit = input("Enter the unit:")
result = temp(temperature_value,unit)

if result != None:
    if unit == "celsius":
        print("Temperature in fahrenheit is:",result)
    else:
        print("Temperature in celsuis is:",result)
else:
    print("Invalid unit")
    
