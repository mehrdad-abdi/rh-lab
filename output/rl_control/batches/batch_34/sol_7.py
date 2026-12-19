import math

def area_tetrahedron(side_length):
    # Calculate the area of one of the equilateral triangles that make up the tetrahedron
    equilateral_triangle_area = math.sqrt(3) * (side_length ** 2) / 4
    # The area of the tetrahedron is four times the area of one equilateral triangle
    tetrahedron_area = 4 * equilateral_triangle_area
    return tetrahedron_area
