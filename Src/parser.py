import pdfplumber


def pdf_reader(file):
    content = ''
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                content += text
    return content


# from pypdf import PdfReader
#
#
# def pdf_reader(pdf_path):
#     reader = PdfReader(pdf_path)
#     content = ''
#
#     for page in reader.pages:
#         page_text = page.extract_text()
#         if page_text:
#             content += page_text +"\n"
#
#     return content
