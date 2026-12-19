import math

def find_Volume(base, height, depth):
    # Calculate the area of the triangular base
    base_area = 0.5 * base * height
    # Calculate the volume of the triangular prism
    volume = base_area * depth
    return volume
