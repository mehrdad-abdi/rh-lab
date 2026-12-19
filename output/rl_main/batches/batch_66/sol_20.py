import math

def area_tetrahedron(side_length):
    base_area = math.sqrt(3) * side_length ** 2
    total_area = 4 * base_area
    return total_area
