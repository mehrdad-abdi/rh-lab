import math

def area_tetrahedron(side):
    """
    Calculate the surface area of a tetrahedron.
    
    Parameters:
    side (float): The length of a side of the tetrahedron.
    
    Returns:
    float: The surface area of the tetrahedron.
    """
    # Calculate the area of one equilateral triangle face
    face_area = (math.sqrt(3) / 4) * (side ** 2)
    # There are 4 faces in a tetrahedron
    total_area = 4 * face_area
    return total_area

# Check function to verify the correctness of the solution
def check_function():
    assert math.isclose(area_tetrahedron(3), 15.588457268119894), "Test case 1 failed"
    assert math.isclose(area_tetrahedron(20), 692.8203230275509), "Test case 2 failed"
    assert math.isclose(area_tetrahedron(10), 173.20508075688772), "Test case 3 failed"
    print("All test cases passed!")

check_function()
