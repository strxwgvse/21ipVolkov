import math as m

#task 1
x = float(input())
print(m.floor(x) + m.ceil(x))

#task 2
x1 = float(input())
y1 = float(input())
x2 = float(input())
y2 = float(input())
print(m.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2))

#task 3
num = int(input())
print(f'The digit in the thousands place equals {num // 1000}')
print(f'The digit in the hundreds place equals {(num // 100) % 10}')
print(f'The digit in the tens place equals {(num // 10) % 10}')
print(f'The digit in the units place equals {num % 10}')

#task 4
n = int(input())
k = int(input())
print(n // k)
print(n % k)

#task 5
mins = int(input())
print(f"{mins} minutes - {mins // 60} hours {mins % 60} minutes.")

#task 6
x = float(input())
r = (x * m.pi) / 180
print(m.sin(r) + m.cos(r) + m.tan(r) ** 2)

#task 7
compart = int(input())
print((compart - 1) // 4 + 1)