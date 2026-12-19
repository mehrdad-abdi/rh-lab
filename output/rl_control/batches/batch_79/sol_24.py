import math

def find_Volume(base_length, height, prism_depth):
    # Calculate the area of the triangular base
    base_area = 0.5 * base_length * height
    # Calculate the volume of the prism
    volume = base_area * prism_depth
    return volume

# Test cases
assert find_Volume(10,8,6) == 240
assert find_Volume(3,2,2) == 6
assert find_Volume(1,2,1) == 1
