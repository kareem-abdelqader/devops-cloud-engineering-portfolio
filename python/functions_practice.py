def double(number):
    """Return a number multiplied by two."""
    return number * 2


def show_double(number):
    """Print a doubled value without returning a result."""
    print(number * 2)


result = double(5)
print(f"Returned value: {result}")

show_double(10)
print(f"Using the returned value in an expression: {double(10) + 1}")
