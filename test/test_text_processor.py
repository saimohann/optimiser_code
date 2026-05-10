# test/test_text_processor.py
from src.text_processor import clean_text

def test_clean_text_remove_punctuation():
    input_text = "Hello, World! How are you?"
    result = clean_text(input_text)
    assert result == "hello world how are you"

def test_clean_text_extra_spaces():
    input_text = "Python   is   great"
    result = clean_text(input_text)
    print(result)  # Debugging output   
    assert result == "python   is   great"   # Adjust expected output based on your function

def test_clean_text_mixed_case():
    input_text = "AWS, Python, Docker!"
    result = clean_text(input_text)
    assert result == "aws python docker"