import math

def area_tetrahedron(side_length):
    # Calculate the area of each triangular face of the tetrahedron
    face_area = math.sqrt(3) * (side_length ** 2)
    # There are 4 faces in a tetrahedron
    total_area = 4 * face_area
    return total_area
