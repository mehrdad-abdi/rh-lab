import math

def area_tetrahedron(side):
    a, b, c, d = side, side, side, side  # All edges are equal for a regular tetrahedron
    return (math.sqrt(3)/4) * a**2
