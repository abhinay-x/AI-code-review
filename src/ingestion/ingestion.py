import os

def load_file_content(file_path):
    """
    Reads the content of a file.
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        return f"Error reading file: {e}"

def load_uploaded_file(uploaded_file):
    """
    Reads content from a Streamlit UploadedFile object.
    """
    try:
        # Streamlit UploadedFile acts like a file object
        string_data = uploaded_file.getvalue().decode("utf-8")
        return string_data
    except Exception as e:
        return f"Error reading uploaded file: {e}"
