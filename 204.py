#1
def square(num):
    """число в квадрат."""
    return num ** 2

def cube(num):
    """число в куб."""
    return num ** 3

def cube_of_square(num):
    """куб квадрата числа."""
    squared = square(num)
    cubed = cube(squared)
    print(cubed)
cube_of_square(2)
cube_of_square(3)
