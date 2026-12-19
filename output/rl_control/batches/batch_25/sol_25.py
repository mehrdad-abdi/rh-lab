import math

def perfect_squares(a, b):
    # Ensure a is less than b for the loop
    if a > b:
        a, b = b, a
    
    # List to store the perfect squares
    squares = []
    
    # Loop from a to b (inclusive)
    for num in range(a, b + 1):
        # Check if the number is a perfect square
        if math.isqrt(num) ** 2 == num:
            squares.append(num)
    
    return squares

# Test the function
assert perfect_squares(1,30)==[1, 4, 9, 16, 25]
assert perfect_squares(50,100)==[64, 81, 100]
assert perfect_squares(100,200)==[100, 121, 144, 169, 196]
