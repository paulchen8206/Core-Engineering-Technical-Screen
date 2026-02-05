def sort(width: float, height: float, length: float, mass: float) -> str:
    """Sort packages based on volume and mass criteria.
    
    Package sorting rules:
    - BULKY: volume >= 1,000,000 cm³ OR any dimension >= 150 cm
    - HEAVY: mass >= 20 kg
    - REJECTED: Both bulky AND heavy
    - SPECIAL: Either bulky OR heavy (but not both)
    - STANDARD: Neither bulky nor heavy
    
    Args:
        width: Package width in cm (must be non-negative)
        height: Package height in cm (must be non-negative)
        length: Package length in cm (must be non-negative)
        mass: Package mass in kg (must be non-negative)
    
    Returns:
        Stack assignment: "REJECTED", "SPECIAL", or "STANDARD"
    
    Raises:
        ValueError: If any dimension or mass is negative
    """
    # Validate inputs: all dimensions and mass must be non-negative
    if width < 0 or height < 0 or length < 0 or mass < 0:
        raise ValueError("All input values must be non-negative.")

    # Determine if package is bulky
    # Bulky if any dimension >= 150cm OR volume >= 1,000,000 cm³
    max_dimension = max(width, height, length)
    volume = width * height * length
    is_bulky = max_dimension >= 150 or volume >= 1_000_000
    
    # Determine if package is heavy (mass >= 20 kg)
    is_heavy = mass >= 20

    # Assign package to appropriate stack based on bulkiness and weight
    # Both conditions met: reject (cannot be handled automatically)
    if is_bulky and is_heavy:
        return "REJECTED"
    # One condition met: requires special handling
    if is_bulky or is_heavy:
        return "SPECIAL"
    # Neither condition met: standard handling
    return "STANDARD"
