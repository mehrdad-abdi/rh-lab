import math

def area_tetrahedron(side):
    # Calculate the area of an equilateral triangle with side length 'side'
    equilateral_triangle_area = math.sqrt(3) * (side ** 2) / 4
    # Each face of a tetrahedron is an equilateral triangle
    total_area = 4 * equilateral_triangle_area
    return total_area
