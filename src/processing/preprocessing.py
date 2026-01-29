import re

def clean_code(code_str):
    """
    Basic cleaning: remove excessive whitespace if needed.
    """
    return code_str.strip()

def extract_comments_python(code_str):
    """
    Extracts comments from Python code.
    Returns a list of comments.
    """
    # Regex for # comments
    # This is a simple regex and might not catch all edge cases or docstrings perfectly
    comment_pattern = r"#.*"
    comments = re.findall(comment_pattern, code_str)
    return comments

def count_lines(code_str):
    return len(code_str.splitlines())
