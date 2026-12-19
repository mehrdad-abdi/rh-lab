import math

def area_tetrahedron(side):
    # Calculate the area of an equilateral triangle
    equilateral_triangle_area = (math.sqrt(3) * side ** 2) / 4
    # Tetrahedron has 4 equilateral triangles
    total_area = 4 * equilateral_triangle_area
    return total_area
