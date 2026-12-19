import math

def area_tetrahedron(side_length):
    # Calculate the area of each of the four triangular faces
    face_area = math.sqrt(3) * (side_length ** 2)
    # Calculate the total surface area of the tetrahedron
    total_surface_area = 4 * face_area
    return total_surface_area
