import math

def find_Volume(base_length, height, prism_height):
    base_area = 0.5 * base_length * height
    volume = base_area * prism_height
    return volume
