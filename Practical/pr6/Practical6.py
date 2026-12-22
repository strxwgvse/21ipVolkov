#task1
temp = float(input("Enter temperature (C): "))
pressure = int(input("Enter systolic blood pressure: "))
pulse = int(input("Enter pulse (bpm): "))

if temp < 35 or temp > 38 or pressure < 105 or pressure > 140 or pulse < 55 or pulse > 110:
    print("Doctor required")
elif 36 <= temp <= 37 and 110 <= pressure <= 130 and 60 <= pulse <= 100:
    print("Doctor required")
else:
    print("Mild malaise")

#task2
n = int(input())

if n < 0 or n > 36:
    print("input error")
elif n == 0:
    print("green")
elif 1 <= n <= 10 or 19 <= n <= 28:
    if n % 2 != 0:
        print("red")
    else:
        print("black")
else:
    if n % 2 != 0:
        print("black")
    else:
        print("red")

#task3
x1 = int(input())
y1 = int(input())
x2 = int(input())
y2 = int(input())

if (x1 + y1) % 2 == (x2 + y2) % 2:
    print("YES")
else:
    print("NO")

#task4
x1 = int(input())
y1 = int(input())
x2 = int(input())
y2 = int(input())

if abs(x1 - x2) == abs(y1 - y2):
    print("YES")
else:
    print("NO")

#task5
x1 = int(input())
y1 = int(input())
x2 = int(input())
y2 = int(input())

if abs(x1 - x2) == abs(y1 - y2) or x1 == x2 or y1 == y2:
    print("YES")
else:
    print("NO")
