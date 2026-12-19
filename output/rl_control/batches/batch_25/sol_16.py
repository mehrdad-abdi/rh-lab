import math

def area_tetrahedron(side_length):
    # Calculate the area of a square with side length (side_length * sqrt(3)) / 2
    square_area = (side_length * math.sqrt(3)) / 2
    # Calculate the area of a equilateral triangle with side length side_length
    triangle_area = math.sqrt(3) * (side_length ** 2) / 4
    # The area of the tetrahedron is the sum of the areas of the four triangles
    return 4 * triangle_area + square_area
