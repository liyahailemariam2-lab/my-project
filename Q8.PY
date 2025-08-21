def fibonacci_series(n):
    ser = []
    a, b = 0, 1
    for i in range(n):
        print(a, end=" ")
        a, b = b, a + b

fibonacci_series(5)