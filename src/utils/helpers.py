"""
Helper utility functions
"""


def format_message(title, content):
    """
    Format a message with title and content
    
    Args:
        title: Message title
        content: Message content
        
    Returns:
        Formatted message string
    """
    return f"{title}\n{'-' * len(title)}\n{content}"


def validate_input(user_input, input_type="string"):
    """
    Validate user input
    
    Args:
        user_input: The input to validate
        input_type: Type of validation ('string', 'int', 'float')
        
    Returns:
        True if valid, False otherwise
    """
    if input_type == "int":
        try:
            int(user_input)
            return True
        except ValueError:
            return False
    elif input_type == "float":
        try:
            float(user_input)
            return True
        except ValueError:
            return False
    return bool(user_input)
