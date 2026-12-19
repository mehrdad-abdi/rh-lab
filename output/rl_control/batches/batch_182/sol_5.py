import math

def area_tetrahedron(side_length):
    # Calculate the height of the tetrahedron
    height = (math.sqrt(6)) / (4 * side_length)
    # Calculate the area of one face
    face_area = 0.5 * side_length ** 2 * height
    # Calculate the total surface area of the tetrahedron
    total_area = 4 * face_area
    return total_area

# Test cases
assert area_tetrahedron(3) == 15.588457268119894
assert area_tetrahedron(20) == 692.8203230275509
assert area_tetrahedron(10) == 173.20508075688772
