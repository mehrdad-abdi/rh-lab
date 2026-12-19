import math

def area_tetrahedron(side_length):
    # Calculate the area of one equilateral triangle
    triangle_area = (math.sqrt(3) / 4) * (side_length ** 2)
    # The total area of a tetrahedron is four times the area of one triangle
    total_area = 4 * triangle_area
    return total_area

# Check function to verify the correctness of the solution
def check_function():
    assert math.isclose(area_tetrahedron(3), 15.588457268119894, rel_tol=1e-9)
    assert math.isclose(area_tetrahedron(20), 692.8203230275509, rel_tol=1e-9)
    assert math.isclose(area_tetrahedron(10), 173.20508075688772, rel_tol=1e-9)
    print("All tests passed!")

# Run the check function to verify the solution
check_function()
