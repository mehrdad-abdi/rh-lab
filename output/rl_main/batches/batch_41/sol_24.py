import math

def area_tetrahedron(side_length):
    # Formula for the surface area of a tetrahedron: S = sqrt(3) * a^2
    surface_area = math.sqrt(3) * math.pow(side_length, 2)
    return surface_area
