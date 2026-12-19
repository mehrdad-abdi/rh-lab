import math

def area_tetrahedron(side_length):
    # Calculate the area of one triangular face
    triangle_area = (math.sqrt(3) / 4) * (side_length ** 2)
    # Calculate the total area of the tetrahedron
    total_area = 4 * triangle_area
    return total_area

# Test cases
assert area_tetrahedron(3) == 15.588457268119894
assert area_tetrahedron(20) == 692.8203230275509
assert area_tetrahedron(10) == 173.20508075688772
