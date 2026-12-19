import math

def area_tetrahedron(side_length):
    # Calculate the area of one triangular face of the tetrahedron
    face_area = (math.sqrt(3) / 4) * (side_length ** 2)
    # Calculate the total surface area of the tetrahedron
    total_surface_area = 4 * face_area
    return total_surface_area
