a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print(f"Original is a = {a} b = {b}")

a = a ^ b
b = a ^ b
a = a ^ b

print(f"When swapped a = {a} and b = {b}")