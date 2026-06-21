from langchain_ollama import ChatOllama

from utils.prompts import SUMMARY_PROMPT


def generate_summary(text):
    llm = ChatOllama(model="llama3")

    prompt = SUMMARY_PROMPT + "\n\nResearch Paper:\n" + text[:12000]
    response = llm.invoke(prompt)

    content = response.content
    if isinstance(content, str):
        return content.strip()
    return str(content).strip()
