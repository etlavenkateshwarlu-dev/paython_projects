'''
25.Implement a basic calculator for addition, subtraction, multiplication, and division.
'''

def basic_calculator(num1, num2, operator):
    if operator == "+":
        return num1 + num2

    elif operator == "-":
        return num1 - num2

    elif operator == "*":
        return num1 * num2

    elif operator == "/":
        if num2 == 0:
            return "Error: Division by zero is not allowed"
        return num1 / num2

    else:
        return "Error: Invalid operator"


# ✅ Examples
print(basic_calculator(10, 5, "+"))  # 15
print(basic_calculator(10, 5, "-"))  # 5
print(basic_calculator(10, 5, "*"))  # 50
print(basic_calculator(10, 5, "/"))  # 2.0
print(basic_calculator(10, 0, "/"))  # Error
print(basic_calculator(10, 5, "%"))  # Invalid operator
