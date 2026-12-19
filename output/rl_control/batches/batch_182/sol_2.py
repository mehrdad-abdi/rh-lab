import math

def area_tetrahedron(side_length):
    # Calculate the area of one face of the tetrahedron
    face_area = math.sqrt(3) / 4 * (side_length ** 2)
    # The area of the tetrahedron is four times the area of one face
    tetrahedron_area = 4 * face_area
    return tetrahedron_area
