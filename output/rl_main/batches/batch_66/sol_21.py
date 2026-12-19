import math

def area_tetrahedron(side_length):
    area_base = math.sqrt(3) * (side_length ** 2)
    area_lateral = math.sqrt(3) * side_length ** 2
    return 4 * area_base + 4 * area_lateral
