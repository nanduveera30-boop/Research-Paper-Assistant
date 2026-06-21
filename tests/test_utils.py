def test_prompts_content():
    from utils.prompts import RAG_PROMPT, SUMMARIZER_PROMPT

    assert RAG_PROMPT is not None
    assert SUMMARIZER_PROMPT is not None
    assert "question" in RAG_PROMPT.lower() or "context" in RAG_PROMPT.lower()
    assert (
        "summary" in SUMMARIZER_PROMPT.lower()
        or "summarize" in SUMMARIZER_PROMPT.lower()
    )


def test_multimedia_imports():
    from utils.multimedia import (
        create_multimedia_documents,
        create_text_document,
        preview_multimedia,
    )

    assert callable(create_multimedia_documents)
    assert callable(create_text_document)
    assert callable(preview_multimedia)
