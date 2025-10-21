# Day 10 - Temperature conversion
def c_to_f(c): return (c * 9/5) + 32
def f_to_c(f): return (f - 32) * 5/9

choice = input("Convert (C)elsius or (F)ahrenheit? ").upper()
if choice == "C":
    c = float(input("Celsius: "))
    print(f"{c} °C = {c_to_f(c):.2f} °F")
else:
    f = float(input("Fahrenheit: "))
    print(f"{f} °F = {f_to_c(f):.2f} °C")
