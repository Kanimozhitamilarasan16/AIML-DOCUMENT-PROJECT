import PyPDF2

def extract_text_from_pdf(pdf_path):
    """
    Extract text from a PDF file.
    """
    text = ""
    try:
        with open(pdf_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception as e:
        print(f"Error reading PDF: {e}")
    return text

if __name__ == "__main__":
    pdf_path = input("Enter the path of the PDF file: ")
    pdf_text = extract_text_from_pdf(pdf_path)
    print("\n===== PDF Text Output =====\n")
    print(pdf_text)
