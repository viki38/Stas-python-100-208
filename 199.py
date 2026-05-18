#1
def square(num):
    print(num ** 2)
square(4)
square(5)

#2
def multiply(a, b):
    print(a * b)
multiply(3, 4)
multiply(2, 7)

#3
def is_even(number):
    if number % 2 == 0:
        print("Число чётное")
    else:
        print("Число нечётное")
is_even(4)
is_even(7)
is_even(0)

#4
def sum_of_squares(numbers):
    total = 0
    for num in numbers:
        total += num ** 2
    return total
print(sum_of_squares([1, 2, 3]))
print(sum_of_squares([2, 4, 6]))
print(sum_of_squares([0, 1, -2]))
