import math

def area_tetrahedron(side_length):
    base_area = math.sqrt(3) * (side_length ** 2)
    height = math.sqrt(6) * (side_length ** 2)
    area = 4 * (base_area * height) / 3
    return area
