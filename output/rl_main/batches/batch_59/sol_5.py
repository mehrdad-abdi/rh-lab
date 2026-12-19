import math

def area_tetrahedron(side_length):
    # Calculate the height of the tetrahedron
    height = math.sqrt(3) * (side_length ** 2)
    # Calculate the area of one of the triangular faces
    face_area = 0.5 * side_length * height
    # Calculate the total area of the four triangular faces
    total_area = 4 * face_area
    return total_area
