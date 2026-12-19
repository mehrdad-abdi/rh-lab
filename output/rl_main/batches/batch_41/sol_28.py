import math

def area_tetrahedron(side_length):
    # Calculate the area of one triangular face using Heron's formula
    semi_perimeter = (3 * side_length) / 2
    area_triangle = math.sqrt(semi_perimeter * (semi_perimeter - side_length) * (semi_perimeter - side_length) * (semi_perimeter - side_length))
    # Calculate the area of the tetrahedron by summing the areas of all four triangular faces
    area_tetrahedron = 4 * area_triangle
    return area_tetrahedron
