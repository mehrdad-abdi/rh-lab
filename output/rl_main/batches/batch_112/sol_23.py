import math

def area_tetrahedron(side):
    # The area of each equilateral triangle face of the tetrahedron
    face_area = math.sqrt(3) * (side ** 2) / 4
    # Total surface area of the tetrahedron
    total_surface_area = 4 * face_area
    return total_surface_area
