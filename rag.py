
from read_pdf import extract_pdf
from chunker import split_text
from embeddings import create_embedding
from vector_store import create_index, search_index, save_index
from test_gemni import generate_answer

import pickle


def build_rag(pdf_file):

   
    pages = extract_pdf(pdf_file)

    
    chunks = split_text(
        pages,
        chunk_size=1000,
        overlap=200
    )

  
    embeddings = create_embedding(chunks)

  
    index = create_index(embeddings)

    save_index(index)

    
    with open("chunks.pkl", "wb") as file:
        pickle.dump(chunks, file)

    return chunks, index


def ask_question(question, chunks, index):

    query_embedding = create_embedding([{
        "text": question
    }])

    results = search_index(
        index,
        query_embedding,
        chunks,
        k=5,
        distance_threshold=1.4
    )

    if not results:
        return {
            "answer": "I couldn't find relevant information in the document.",
            "sources": []
        }

    context = "\n\n".join(
        result["text"] for result in results
    )

    answer = generate_answer(question, context)

    return {
        "answer": answer,
        "sources": results
    }



if __name__ == "__main__":

    chunks, index = build_rag("sample.pdf")

    question = "What can Generative AI tools produce according to the paper?"

    response = ask_question(question, chunks, index)

    print("\nQuestion:")
    print(question)

    print("\nAnswer:")
    print(response["answer"])

    print("\nSources:")

    for source in response["sources"]:
        print("Page:", source["page"])
        print("Text:", source["text"][:300])
