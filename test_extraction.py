from common.text_extraction import extract_text_from_file, save_text

# Test with a dummy PDF file
pdf_text = extract_text_from_file('data/text/dummy.pdf')
save_text('dummy_pdf', pdf_text)

# Test with a dummy HTML file
html_text = extract_text_from_file('data/text/dummy.html')
save_text('dummy_html', html_text)

print("Text extraction and saving complete.")
