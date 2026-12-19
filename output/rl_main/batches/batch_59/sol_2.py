import math

def area_tetrahedron(side_length):
    base_area = (math.sqrt(3) / 4) * (side_length ** 2)
    height = math.sqrt(2) * side_length
    volume = (base_area * height) / 3
    return volume * 4  # Tetrahedron's volume is four times its base volume
