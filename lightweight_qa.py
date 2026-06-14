import pymupdf4llm
from langchain_ollama import ChatOllama

llm = ChatOllama(model="llama3")


def answer_pdf(pdf_path, question):

    markdown = pymupdf4llm.to_markdown(pdf_path)

    prompt = f"""
    You are a document question answering assistant.

    Answer ONLY using the document below.

    DOCUMENT:
    {markdown[:3000]}

    QUESTION:
    {question}
    """

    response = llm.invoke(prompt)

    return response.content