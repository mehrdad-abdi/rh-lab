import math

def area_tetrahedron(side_length):
    # Calculate the area of one face of the tetrahedron
    face_area = math.sqrt(3) * side_length ** 2
    # Calculate the total area of the tetrahedron
    total_area = 4 * face_area
    return total_area
