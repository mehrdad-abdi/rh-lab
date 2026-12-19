import math

def area_tetrahedron(side_length):
    """
    Calculate the area of a tetrahedron.
    
    Parameters:
    side_length (float): The length of the side of the tetrahedron.
    
    Returns:
    float: The area of the tetrahedron.
    """
    # Calculate the area of one equilateral triangle base
    base_area = (math.sqrt(3) / 4) * (side_length ** 2)
    # Calculate the area of the tetrahedron using the formula: (sqrt(2) / 4) * base_area^2
    total_area = (math.sqrt(2) / 4) * (base_area ** 2)
    return total_area

# Check function with provided data points
def check_function():
    assert math.isclose(area_tetrahedron(3), 15.588457268119894, rel_tol=1e-9)
    assert math.isclose(area_tetrahedron(20), 692.8203230275509, rel_tol=1e-9)
    assert math.isclose(area_tetrahedron(10), 173.20508075688772, rel_tol=1e-9)
    print("All tests passed!")

check_function()
