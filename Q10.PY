def sum_of_digits(n):
    return sum(int(digit) for digit in str(n))

num = 1234
print("The sum of the digits of the number", num, "is:", sum_of_digits(num))