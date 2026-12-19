import math

def area_tetrahedron(side_length):
    # Calculate the area of an equilateral triangle
    area_equilateral_triangle = math.sqrt(3) / 4 * side_length ** 2
    # Calculate the area of the tetrahedron
    area_tetrahedron = math.sqrt(2) / 4 * side_length ** 2
    return area_tetrahedron
