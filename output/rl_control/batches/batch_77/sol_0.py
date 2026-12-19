import math

def area_tetrahedron(side_length):
    # Calculate the area of an equilateral triangle with side length
    area_triangle = (math.sqrt(3) / 4) * side_length ** 2
    # Tetrahedron has 4 equilateral triangular faces
    total_area = 4 * area_triangle
    return total_area
