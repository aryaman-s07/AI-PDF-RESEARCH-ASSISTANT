
def split_text(pages, chunk_size=1000, overlap=200):
    chunks = []
    chunk_id = 0

    for page in pages:
        text = page["text"]
        page_number = page["page"]

        start = 0

        while start < len(text):
            end = start + chunk_size
            chunk_text = text[start:end]

            if chunk_text.strip():
                chunks.append({
                    "chunk_id": chunk_id,
                    "page": page_number,
                    "text": chunk_text
                })
                chunk_id += 1

            start += chunk_size - overlap

    return chunks


if __name__ == "__main__":
    from read_pdf import extract_pdf

    pages = extract_pdf("sample.pdf")
    chunks = split_text(pages, chunk_size=1000, overlap=200)

    print("Total chunks:", len(chunks))

    for chunk in chunks[:3]:
        print("\nChunk ID:", chunk["chunk_id"])
        print("Page:", chunk["page"])
        print("Text:", chunk["text"][:300])
