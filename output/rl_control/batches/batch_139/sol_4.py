import math

def area_tetrahedron(side_length):
    # Calculate the area of one equilateral triangle
    area_triangle = (math.sqrt(3) / 4) * (side_length ** 2)
    # Calculate the total surface area of the tetrahedron
    total_surface_area = 4 * area_triangle
    return total_surface_area

# Test cases
assert area_tetrahedron(3) == 15.588457268119894
assert area_tetrahedron(20) == 692.8203230275509
assert area_tetrahedron(10) == 173.20508075688772
