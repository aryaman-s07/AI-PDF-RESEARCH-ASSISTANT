from sentence_transformers import SentenceTransformer
model=SentenceTransformer("all-MiniLM-L6-v2")

def create_embedding(chunks):
    embeddings=model.encode(chunks)
    return  embeddings   


from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")


def create_embedding(chunks):
    texts = [chunk["text"] for chunk in chunks]

    embeddings = model.encode(texts)

    return embeddings


if __name__ == "__main__":
    from read_pdf import extract_pdf
    from chunker import split_text

    pages = extract_pdf("sample.pdf")

    chunks = split_text(
        pages,
        chunk_size=1000,
        overlap=200
    )

    embeddings = create_embedding(chunks)

    print("Total chunks:", len(chunks))
    print("Embedding shape:", embeddings.shape)
    print("First embedding:", embeddings[0])
