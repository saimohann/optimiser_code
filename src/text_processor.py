from config import PUNCTUATION_MARKS, CONVERT_TO_LOWERCASE

def clean_text(text):
    """
    Clean the input text by removing unwanted characters and formatting.

    Args:
        text (str): The input text to be cleaned.

    Returns:
        str: The cleaned text.
    """

    # Remove leading and trailing whitespace
    text = text.strip()

    # Remove unwanted punctuation marks
    text = text.translate(str.maketrans('', '', PUNCTUATION_MARKS))

    # Convert to lowercase if specified
    if CONVERT_TO_LOWERCASE:
        text = text.lower()

    return text