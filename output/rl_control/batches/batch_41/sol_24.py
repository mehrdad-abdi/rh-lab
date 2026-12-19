import math

def area_tetrahedron(side_length):
    # Formula for the surface area of a tetrahedron: S = sqrt(3) * a^2
    return math.sqrt(3) * (side_length ** 2)
