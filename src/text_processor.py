from config import PUNCTUATION_MARKS, CONVERT_TO_LOWERCASE, STOP_WORDS, MIN_WORD_LENGTH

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

def extract_keywords(text):
    """
    Extract keywords from text by removing stop words and short words.
    
    Args:
        text (str): The input text to extract keywords from.
    
    Returns:
        set: A set of extracted keywords.
    """
    # Step 1: Clean the text using clean_text()
    # Step 2: Split text into words using .split()
    # Step 3: Filter words:
    #         - NOT in STOP_WORDS
    #         - AND length >= MIN_WORD_LENGTH
    # Step 4: Return as a set (removes duplicates automatically)

    extracted_keywords = set()

    cleaned_text = clean_text(text)

    split_text = cleaned_text.split()

    for word in split_text:
        if word not in STOP_WORDS and len(word) >= MIN_WORD_LENGTH:
            extracted_keywords.add(word)
        
    return(extracted_keywords)


def read_file(file_path):
    """
    Read content from any text file.
    
    Args:
        file_path (str): Path to the file.
    
    Returns:
        str: File content, or empty string if error.
    """

    try:
        with open(file_path, encoding="utf-8") as f:
            content = f.read()
            return content
    except FileNotFoundError:
        print(f"Error: File not found at {file_path}")
        return ""
    except Exception as e:
        print(f"Error reading the file: {e}")
        return ""
    

        


# text = "I have strong Python and Java skills with 5 years experience"
# print(extract_keywords(text))

# resume_text = read_file("data/sample_resume.txt")
# jd_text = read_file("data/sample_jd.txt")

# print(resume_text)
# print("----------")
# print(jd_text)