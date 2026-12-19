import math

def area_tetrahedron(side_length):
    # Calculate the area of one triangular face
    triangle_area = math.sqrt(3) * (side_length ** 2) / 4
    # Calculate the total surface area of the tetrahedron
    total_area = 4 * triangle_area
    return total_area
