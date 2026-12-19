import math

def area_tetrahedron(side_length):
    # Calculate the area of one of the four triangular faces
    face_area = (math.sqrt(3) / 4) * (side_length ** 2)
    # Tetrahedron has four faces, so the total surface area is four times the area of one face
    total_surface_area = 4 * face_area
    return total_surface_area

# Test cases
assert area_tetrahedron(3) == 15.588457268119894
assert area_tetrahedron(20) == 692.8203230275509
assert area_tetrahedron(10) == 173.20508075688772
