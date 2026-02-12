def characteristic(num_string):
    """
    Extracts the characteristic (integer part) from a number string.
    
    Returns:
        tuple: (bool, int) - (True, characteristic) if valid, (False, 0) if invalid
    """
    if not isinstance(num_string, str):
        return (False, 0)
    
    cleaned_string = num_string.strip()

    negative = False
    if cleaned_string.startswith("-"):
        negative = True
        cleaned_string = cleaned_string[1:]

    if cleaned_string.count(".") != 1:
        return (False, 0)

    integer_part, fractional_part = cleaned_string.split(".")

    if not integer_part.isdigit() or not fractional_part.isdigit():
        return (False, 0)

    value = int(integer_part)

    if negative:
        value = -value

    return (True, value)

def mantissa(num_string):
    """
    Extracts the mantissa (fractional part) from a number string.
    
    Returns:
        tuple: (bool, int, int) - (True, numerator, denominator) if valid, (False, 0, 0) if invalid
    """
    if not isinstance(num_string, str):
        return (False, 0, 0)

    cleaned_string = num_string.strip()

    if cleaned_string.startswith("-"):
        cleaned_string = cleaned_string[1:]

    if cleaned_string.count(".") != 1:
        return (False, 0, 0)

    integer_part, fractional_part = cleaned_string.split(".")

    if not integer_part.isdigit() or not fractional_part.isdigit():
        return (False, 0, 0)

    numerator = int(fractional_part)
    
    denominator = 10 ** len(fractional_part)

    return (True, numerator, denominator)