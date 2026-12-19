import math

def area_tetrahedron(side):
    # Calculate the area of one equilateral triangle with side length 'side'
    area_triangle = (math.sqrt(3) / 4) * (side ** 2)
    # Tetrahedron has 4 equilateral triangles
    total_area = 4 * area_triangle
    return total_area
