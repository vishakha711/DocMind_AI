# utils/pdf_loader.py

# Import PyMuPDF
import fitz


def extract_text_from_pdf(uploaded_file):
    extracted_text = ""
    try:
        # Read uploaded PDF directly from memory
        pdf_document = fitz.open(
            stream=uploaded_file.read(),
            filetype="pdf"
        )
        # Loop through all pages
        for page in pdf_document:

            # Extract text from current page
            extracted_text += page.get_text()

            # Add newline after every page
            extracted_text += "\n"

        # Close the document
        pdf_document.close()

        uploaded_file.seek(0)

        return extracted_text

    except Exception as e:
        print(f"Error while extracting PDF text: {e}")
        return ""