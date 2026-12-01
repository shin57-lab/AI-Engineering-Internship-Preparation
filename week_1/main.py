from calculator_my import add, subtract, multiplay

first_num = int(input("Enter first number: "))
second_num = int(input("Enter second number: "))

result_1 = add(first_num, second_num)
print(f"Addition: {result_1}")
result_2 = subtract(first_num, second_num)
print(f"Subtraction: {result_2}")
result_3 = multiplay(first_num, second_num)
print(f"Multiplication: {result_3}")
