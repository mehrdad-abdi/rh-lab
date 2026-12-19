import math

def area_tetrahedron(side_length):
    # Calculate the area of one equilateral triangle face
    face_area = math.sqrt(3) * (side_length ** 2) / 4
    # Calculate the total area of the four faces
    total_area = 4 * face_area
    return total_area
