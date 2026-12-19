import math

def area_tetrahedron(side_length):
    # Calculate the area of an equilateral triangle
    triangle_area = (math.sqrt(3) / 4) * (side_length ** 2)
    # Calculate the volume of the tetrahedron
    volume = (math.sqrt(2) / 12) * (side_length ** 3)
    # Calculate the surface area of the tetrahedron
    surface_area = 4 * triangle_area
    return surface_area

# Test cases
assert area_tetrahedron(3) == 15.588457268119894
assert area_tetrahedron(20) == 692.8203230275509
assert area_tetrahedron(10) == 173.20508075688772
