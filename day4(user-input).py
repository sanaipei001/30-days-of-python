# Day 4 - User input
name = input("What's your name? ")
age = input("How old are you? ")

print(f"Hello {name}, you are {age} years old.")

height = input("What's your height in meters? ")

is_student = input("Are you a student? (yes/no) ").lower() == 'yes'

print(f"Your height is {height} meters and it is {'true' if is_student else 'false'} that you are a student.")