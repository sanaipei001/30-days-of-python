# Day 11 - Conditional (ternary) expressions
x = int(input("Enter a number: "))
parity = "even" if x % 2 == 0 else "odd"
print(f"{x} is {parity}")

age = int(input("Enter your age: "))
status = "adult" if age >= 18 else "minor"
print(f"You are an {status}.")  