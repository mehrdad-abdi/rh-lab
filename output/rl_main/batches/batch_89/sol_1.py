import math

def area_tetrahedron(side_length):
    # Calculate the area of one equilateral triangle on the base
    base_area = (math.sqrt(3) / 4) * (side_length ** 2)
    # Calculate the total surface area of the tetrahedron
    total_surface_area = 4 * base_area
    return total_surface_area
