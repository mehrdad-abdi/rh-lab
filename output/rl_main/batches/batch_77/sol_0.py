import math

def area_tetrahedron(side_length):
    base_area = 0.25 * math.sqrt(3) * (side_length ** 2)
    height = math.sqrt(6) * (side_length ** 2) / 4
    total_area = 4 * base_area
    return total_area
