# Step 1: Inputs theeskovadam
num1 = float(input("Enter any number: "))
num2 = float(input("Enter second number: "))
operator = input("Enter an operator (+, -, *, /): ")

# Step 2 & 3: Calculation & Error checking
if operator == '+':
    print(f"Result: {num1 + num2}")
elif operator == '-':
    print(f"Result: {num1 - num2}")
elif operator == '*':
    print(f"Result: {num1 * num2}")
elif operator == '/':
    if num2 == 0:
        print("Error: Cannot divide by zero!")
    else:
        print(f"Result: {num1 / num2}")
else:
    print("Invalid operator!")
