import math

def area_tetrahedron(side_length):
    # Calculate the area of one of the triangular faces of the tetrahedron
    area_triangle = math.sqrt(3) / 4 * side_length ** 2
    # The total surface area of the tetrahedron is four times the area of one face
    total_area = 4 * area_triangle
    return total_area

# Test cases
assert area_tetrahedron(3) == 15.588457268119894
assert area_tetrahedron(20) == 692.8203230275509
assert area_tetrahedron(10) == 173.20508075688772
