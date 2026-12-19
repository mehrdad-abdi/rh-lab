import math

def find_Volume(a, b, c):
    s = (a + b + c) / 2  # Semi-perimeter
    area = math.sqrt(s * (s - a) * (s - b) * (s - c))  # Area of the triangular base
    volume = area * c  # Volume of the prism
    return volume
