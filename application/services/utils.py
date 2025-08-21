import uuid

def generate_case_id():

    """
    Generates a unique case ID using UUID4.
    Returns:
        str: A unique case ID.
    """
    
    return str(uuid.uuid4())
