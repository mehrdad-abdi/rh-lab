import math

def area_tetrahedron(sides):
    a, b, c, d, e, f = sides
    # Calculate the semi-perimeter
    s = (a + b + c + d) / 2
    # Calculate the area using Heron's formula
    area = math.sqrt(s * (s - a) * (s - b) * (s - c))
    return area
