import math

def area_tetrahedron(side_length):
    # Calculate the area of each triangular face
    area_face = (math.sqrt(3) * side_length ** 2) / 4
    # Calculate the total area of the tetrahedron
    total_area = 4 * area_face
    return total_area
