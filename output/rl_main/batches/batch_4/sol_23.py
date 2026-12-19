import math

def area_tetrahedron(a):
    # Calculate the area of a square with side a
    square_area = a * a
    # The area of a tetrahedron is one-fourth the area of a square with side a
    area_tetrahedron = square_area / 4
    return area_tetrahedron
