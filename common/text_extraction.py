from pdfminer.high_level import extract_text
from bs4 import BeautifulSoup

def extract_text_from_file(filepath):
    """
    Extracts text from a given file (PDF or HTML).
    """
    if filepath.endswith('.pdf'):
        try:
            return extract_text(filepath)
        except Exception as e:
            print(f"Error extracting text from {filepath}: {e}")
            return ""
    elif filepath.endswith('.html'):
        with open(filepath, 'r') as f:
            soup = BeautifulSoup(f, 'html.parser')
            return soup.get_text()
    else:
        with open(filepath, 'r') as f:
            return f.read()

def save_text(paper_id, text):
    """
    Saves the extracted text to the data/text directory.
    """
    with open(f"data/text/{paper_id}.txt", "w") as f:
        f.write(text)
