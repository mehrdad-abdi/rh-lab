import math

def find_Volume(base_length, base_width, height):
    # Calculate the area of the triangular base
    base_area = 0.5 * base_length * base_width
    
    # Calculate the volume of the prism
    volume = base_area * height
    
    return volume
