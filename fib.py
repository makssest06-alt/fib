start, end = map(int, input().split())

fib_numbers = []
a, b = 0, 1
while a <= end:
    if a >= start:
        fib_numbers.append(a)
    a, b = b, a + b
if fib_numbers:
    print(*fib_numbers)
else:
    print("В заданном диапазоне нет чисел Фибоначчи")
