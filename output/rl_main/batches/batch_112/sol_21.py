import math

def area_tetrahedron(side_length):
    # Calculate the area of one equilateral triangle with side length 'side_length'
    triangle_area = (math.sqrt(3) * (side_length ** 2)) / 4
    # Tetrahedron has 4 equilateral triangles
    total_area = 4 * triangle_area
    return total_area
