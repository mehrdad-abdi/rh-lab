import math

def area_tetrahedron(side_length):
    # Formula for the area of a tetrahedron
    # A = sqrt(3) * a^2 / 4
    area = math.sqrt(3) * side_length**2 / 4
    return area
