
import hashlib
import streamlit as st

from rag import build_rag, ask_question

st.title("AI PDF RESEARCH ASSISTANT")
st.write("Upload a PDF and ask questions about it.")


if "chunks" not in st.session_state:
    st.session_state.chunks = None

if "index" not in st.session_state:
    st.session_state.index = None

if "messages" not in st.session_state:
    st.session_state.messages = []

if "file_hash" not in st.session_state:
    st.session_state.file_hash = None


uploaded_file = st.file_uploader(
    "Upload your PDF",
    type=["pdf"]
)


if uploaded_file is not None:

    file_hash = hashlib.md5(
        uploaded_file.getvalue()
    ).hexdigest()

    if st.session_state.file_hash != file_hash:

        st.write("Processing PDF...")

        try:
            with st.spinner("Creating embeddings and FAISS index..."):

                chunks, index = build_rag(uploaded_file)

            st.session_state.chunks = chunks
            st.session_state.index = index
            st.session_state.file_hash = file_hash
            st.session_state.messages = []

            st.success("PDF processed successfully!")

        except Exception as e:

            st.error(f"Error processing PDF: {e}")


if st.session_state.chunks is not None:

    st.write(
        "Number of chunks:",
        len(st.session_state.chunks)
    )



for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.write(message["content"])

        if message["role"] == "assistant" and "sources" in message:

            with st.expander("View PDF sources"):

                for source in message["sources"]:

                    st.write(
                        f"**Page {source['page']} | "
                        f"Chunk {source['chunk_id'] + 1}**"
                    )

                    st.write(source["text"])

                    st.divider()



if st.session_state.chunks is not None:

    question = st.text_input(
        "Ask a question about your PDF"
    )

    if st.button("Ask"):

        if question.strip():

            st.session_state.messages.append({
                "role": "user",
                "content": question
            })

            with st.spinner(
                "Searching document and generating answer..."
            ):

                response = ask_question(
                    question,
                    st.session_state.chunks,
                    st.session_state.index
                )

            st.session_state.messages.append({
                "role": "assistant",
                "content": response["answer"],
                "sources": response["sources"]
            })

            st.rerun()

        else:

            st.warning("Please enter a question.")

