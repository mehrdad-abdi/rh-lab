import math

def area_tetrahedron(side_length):
    # Calculate the area of one equilateral triangle
    triangle_area = (math.sqrt(3) * (side_length ** 2)) / 4
    # Since a tetrahedron has 4 equilateral triangles, multiply the area of one triangle by 4
    total_area = 4 * triangle_area
    return total_area
