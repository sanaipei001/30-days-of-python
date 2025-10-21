# Day 20 - Nested loops (multiplication table)
for i in range(1, 6):
    for j in range(1, 6):
        print(f"{i*j:3}", end=" ")
    print()
print("Multiplication table complete!")