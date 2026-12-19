import math

def area_tetrahedron(side_length):
    # Calculate the area of the equilateral triangle that makes up one face of the tetrahedron
    face_area = (math.sqrt(3) / 4) * (side_length ** 2)
    # The total area of the tetrahedron is four times the area of one face
    total_area = 4 * face_area
    return total_area
