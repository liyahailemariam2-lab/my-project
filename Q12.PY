def fibonacci_recursive(n):
    if n <= 1:
        return n
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)

num = 10
print("The Fibonacci of 10th term is", fibonacci_recursive(num))