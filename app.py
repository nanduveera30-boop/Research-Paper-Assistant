import hashlib
import os
import streamlit as st

from utils.multimedia import (
    create_multimedia_documents,
    create_text_document,
    preview_multimedia
)
from utils.pdf_loader import load_pdf, split_documents
from utils.rag import create_vectorstore, get_answer
from utils.summarizer import generate_summary
from lightweight_qa import answer_pdf


def make_upload_key(files):
    hash_obj = hashlib.sha256()

    for file in files:
        try:
            data = file.getbuffer()
        except Exception:
            try:
                data = file.getvalue()
            except Exception:
                file.seek(0)
                data = file.read()
                file.seek(0)

        if isinstance(data, str):
            data = data.encode("utf-8")

        if hasattr(file, "name"):
            hash_obj.update(file.name.encode("utf-8"))

        hash_obj.update(data)

    return hash_obj.hexdigest()


st.set_page_config(
    page_title="Research Paper Assistant",
    page_icon="📄",
    layout="wide"
)

st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(180deg, #F5F6FF 0%, #FFFFFF 100%);
    }

    .css-18e3th9 {
        padding-top: 2rem;
    }

    .stButton>button {
        background-color: #4F46E5;
        color: white;
        border-radius: 12px;
        font-weight: 600;
    }

    .stButton>button:hover {
        background-color: #4338CA;
    }

    .stTextInput>div>div>input {
        border-radius: 12px;
    }

    .stFileUploader {
        border-radius: 16px;
        background: #ffffffdd;
        padding: 1rem;
    }

    .stMarkdown p {
        line-height: 1.6;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("📄 Research Paper Assistant")

st.markdown(
    """
    Streamlit assistant for research papers, text files,
    multimedia uploads, RAG search, and PyMuPDF4LLM QA.
    """
)

with st.expander("How it works", expanded=False):
    st.write(
        "1. Upload PDF, text, or multimedia files.\n"
        "2. Build a retrieval index from uploaded content.\n"
        "3. Generate summaries.\n"
        "4. Ask questions using either RAG or PyMuPDF4LLM mode."
    )

if "vectorstore" not in st.session_state:
    st.session_state["vectorstore"] = None
    st.session_state["documents"] = []
    st.session_state["uploaded_files"] = []
    st.session_state["pdf_path"] = None

upload_tab, chat_tab = st.tabs(
    [
        "Upload + Summary",
        "RAG Chat"
    ]
)

# =====================================================
# Upload Tab
# =====================================================

with upload_tab:

    st.subheader("Upload content")

    left, right = st.columns(2)

    with left:

        uploaded_pdf = st.file_uploader(
            "Upload PDF",
            type=["pdf"],
            key="pdf_upload"
        )

        uploaded_text = st.file_uploader(
            "Upload text file",
            type=["txt"],
            key="text_upload"
        )

    with right:

        uploaded_media = st.file_uploader(
            "Upload multimedia files",
            type=[
                "png",
                "jpg",
                "jpeg",
                "gif",
                "bmp",
                "mp3",
                "wav",
                "ogg",
                "m4a",
                "mp4",
                "mov",
                "webm",
                "avi"
            ],
            accept_multiple_files=True,
            key="media_upload"
        )

        st.info(
            "Preview images, audio, and video files. "
            "Multimedia content is included as contextual metadata."
        )

    index_button = st.button("Index uploaded content")

    if index_button:

        if not uploaded_pdf and not uploaded_text and not uploaded_media:
            st.warning("Upload at least one file before indexing.")

        else:
            try:

                with st.spinner("Indexing your content..."):

                    documents = []
                    file_references = []

                    if uploaded_pdf is not None:

                        os.makedirs("data", exist_ok=True)

                        pdf_path = os.path.join(
                            "data",
                            uploaded_pdf.name
                        )

                        st.session_state["pdf_path"] = pdf_path

                        with open(pdf_path, "wb") as f:
                            f.write(uploaded_pdf.getbuffer())

                        documents.extend(load_pdf(pdf_path))

                        file_references.append(uploaded_pdf)

                    if uploaded_text is not None:

                        documents.append(
                            create_text_document(
                                uploaded_text.getvalue(),
                                uploaded_text.name
                            )
                        )

                        file_references.append(uploaded_text)

                    if uploaded_media:

                        documents.extend(
                            create_multimedia_documents(uploaded_media)
                        )

                        file_references.extend(uploaded_media)

                    chunks = split_documents(documents)

                    st.session_state["vectorstore"] = (
                        create_vectorstore(chunks)
                    )

                    st.session_state["documents"] = documents
                    st.session_state["uploaded_files"] = file_references

                st.success("Content indexed successfully.")

            except Exception as e:
                st.error(f"Indexing failed: {e}")
                st.exception(e)

    if st.session_state["vectorstore"] is not None:

        st.markdown("### Uploaded content preview")

        preview_cols = st.columns(2)

        for idx, file in enumerate(st.session_state["uploaded_files"]):

            with preview_cols[idx % 2]:

                st.write(f"**{file.name}**")

                preview_multimedia(
                    file,
                    st
                )

        if st.button("Generate summary"):

            paper_text = "\n".join(
                [
                    doc.page_content
                    for doc in st.session_state["documents"]
                ]
            )

            with st.spinner("Generating summary..."):
                summary = generate_summary(paper_text)

            st.markdown("### Summary")
            st.write(summary)

# =====================================================
# Chat Tab
# =====================================================

with chat_tab:

    st.subheader("Ask questions")

    mode = st.radio(
        "Choose QA Mode",
        [
            "RAG (FAISS)",
            "PyMuPDF4LLM"
        ]
    )

    if st.session_state["vectorstore"] is None:

        st.warning(
            "Upload and index your content first "
            "in the Upload + Summary tab."
        )

    else:

        question = st.text_input(
            "Ask a question about your uploaded content",
            key="chat_question"
        )

        if question:

            try:

                with st.spinner("Generating answer..."):

                    if mode == "RAG (FAISS)":

                        answer = get_answer(
                            st.session_state["vectorstore"],
                            question
                        )

                    else:

                        if not st.session_state["pdf_path"]:
                            st.error(
                                "Please upload a PDF first."
                            )
                            st.stop()

                        answer = answer_pdf(
                            st.session_state["pdf_path"],
                            question
                        )

                st.markdown("### Answer")
                st.write(answer)

                if mode == "RAG (FAISS)":

                    st.markdown("---")
                    st.markdown("#### Source snippets used")

                    evidence = (
                        st.session_state["vectorstore"]
                        .similarity_search(
                            question,
                            k=4
                        )
                    )

                    for idx, doc in enumerate(
                        evidence,
                        start=1
                    ):

                        source = doc.metadata.get(
                            "source",
                            "Unknown"
                        )

                        st.markdown(
                            f"**{idx}. {source}**"
                        )

                        st.write(
                            doc.page_content
                        )

            except Exception as e:

                st.error(
                    f"Question answering failed: {e}"
                )

                st.exception(e)