import math

def area_tetrahedron(side_length):
    base_area = math.sqrt(3) * (side_length ** 2)
    height = (3 * math.sqrt(6) * (side_length ** 3)) / (16 * (2 ** 0.5))
    return base_area * height
