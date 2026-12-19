import math

def area_tetrahedron(side_length):
    # Calculate the area of one face of the tetrahedron
    face_area = math.sqrt(3) * (side_length ** 2)
    # Since a tetrahedron has four faces, multiply the face area by 4
    total_area = 4 * face_area
    return total_area
