import math

def area_tetrahedron(side_length):
    # Calculate the area of one equilateral triangle base of the tetrahedron
    base_area = (math.sqrt(3) / 4) * (side_length ** 2)
    
    # The total area of the tetrahedron is four times the area of one base
    total_area = 4 * base_area
    return total_area
