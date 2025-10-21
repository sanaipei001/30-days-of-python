# Day 19 - Countdown timer
import time

seconds = int(input("Countdown seconds: "))
for i in range(seconds, 0, -1):
    print(i)
    time.sleep(1)
print("Time's up!")
print("Countdown complete!")