value1 = int(input("Enter the value1:"))
operator = input("Enter the operator:")
value2 = int(input("Enter the value2:"))

if operator == "+":
    print(value1+value2)
elif operator == "-":
    print(value1-value2)
elif operator == "*":
    print(value1*value2)
elif operator == "/":
    print(value1/value2)
else:
    print("values are invalid")