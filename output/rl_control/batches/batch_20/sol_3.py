def find_Volume(height, base_length, base_width):
    # Calculate the area of the triangular base
    area = (base_length * base_width) / 2
    
    # Multiply the area by the height to find the volume
    volume = area * height
    
    # Return the calculated volume
    return volume
