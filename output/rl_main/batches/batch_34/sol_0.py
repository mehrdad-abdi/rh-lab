import math

def area_tetrahedron(side_length):
    # Calculate the area of a triangle using Heron's formula
    s = (3 * side_length) / 2  # Semi-perimeter
    area_triangle = math.sqrt(s * (s - side_length) * (s - 2 * side_length) * (s - 3 * side_length))
    # The area of the tetrahedron is four times the area of a triangle
    return 4 * area_triangle
