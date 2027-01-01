
from pypdf import PdfReader

def extract_pdf(pdf_file):
    reader = PdfReader(pdf_file)

    pages = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text()

        if text:
            pages.append({
                "page": page_number,
                "text": text
            })

    return pages


if __name__ == "__main__":
    pages = extract_pdf("sample.pdf")

    for page in pages:
        print(f"\nPage {page['page']}")
        print(page["text"][:500])
