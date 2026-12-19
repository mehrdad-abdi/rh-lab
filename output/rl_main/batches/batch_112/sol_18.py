import math

def area_tetrahedron(side_length):
    # Calculate the area of one equilateral triangle face
    triangle_area = (math.sqrt(3) / 4) * (side_length ** 2)
    # Since a tetrahedron has 4 equilateral triangle faces
    total_area = 4 * triangle_area
    return total_area
