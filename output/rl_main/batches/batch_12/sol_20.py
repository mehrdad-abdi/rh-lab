import math

def next_Perfect_Square(x):
    # Calculate the square root of x, round it up, and then square it to get the next perfect square
    return (math.ceil(math.sqrt(x)) ** 2)
