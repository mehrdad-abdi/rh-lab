import math

def area_tetrahedron(a):
    # Base area of the equilateral triangle
    base_area = (math.sqrt(3) / 4) * (a ** 2)
    # Height of the tetrahedron
    height = math.sqrt(6) * (a ** 2) / 4
    # Area of the tetrahedron
    area = (1/3) * base_area * height
    return area
