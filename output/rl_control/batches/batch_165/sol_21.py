import math

def area_tetrahedron(side_length):
    """
    Calculate the surface area of a tetrahedron.
    
    :param side_length: The length of a side of the tetrahedron.
    :return: The surface area of the tetrahedron.
    """
    # Calculate the area of one equilateral triangle face
    triangle_area = (math.sqrt(3) / 4) * (side_length ** 2)
    # Tetrahedron has 4 equilateral triangle faces
    total_area = 4 * triangle_area
    return total_area

# Check function with provided data points
def check_function():
    assert math.isclose(area_tetrahedron(3), 15.588457268119894, rel_tol=1e-9)
    assert math.isclose(area_tetrahedron(20), 692.8203230275509, rel_tol=1e-9)
    assert math.isclose(area_tetrahedron(10), 173.20508075688772, rel_tol=1e-9)
    print("All test cases passed!")

check_function()
