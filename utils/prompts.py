SUMMARY_PROMPT = """
You are a research assistant.

Read the research paper content and provide:

1. Title (if available)
2. Research Objective
3. Methodology
4. Key Findings
5. Conclusion

Keep the summary concise and easy to understand.
"""

QA_PROMPT = """
You are a helpful research paper assistant.

Use only the provided context to answer the question.

If the answer is not found in the context, say:
'I could not find that information in the uploaded paper.'

Context:
{context}

Question:
{question}

Answer:
"""
