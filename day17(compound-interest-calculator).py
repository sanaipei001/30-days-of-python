# Day 17 - Compound interest
P = float(input("Principal (P): "))
r = float(input("Annual rate (e.g. 0.05): "))
n = int(input("Times compounded per year (n): "))
t = int(input("Years (t): "))

A = P * (1 + r / n) ** (n * t)
print(f"Amount after {t} years: {A:.2f}")
