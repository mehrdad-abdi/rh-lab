import math

def area_tetrahedron(side):
    # Calculate the area of a triangle using Heron's formula
    s = (side**2 + side**2 + side**2) / 2
    area_triangle = math.sqrt(s * (s - side) * (s - side) * (s - side))
    # The area of the tetrahedron is 1/6 of the area of one of its triangles
    return area_triangle / 6
