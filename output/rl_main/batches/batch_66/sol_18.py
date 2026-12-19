import math

def area_tetrahedron(side_length):
    # Calculate the area of one equilateral triangle face of the tetrahedron
    face_area = (math.sqrt(3) / 4) * (side_length ** 2)
    # The total surface area of a tetrahedron with four equilateral triangle faces is 4 times the area of one face
    total_surface_area = 4 * face_area
    return total_surface_area
