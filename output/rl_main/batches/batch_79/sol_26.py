import math

def find_Volume(base_length, base_width, height):
    # The formula for the volume of a triangular prism is (1/2) * base_area * height
    base_area = 0.5 * base_length * base_width
    volume = base_area * height
    return volume
