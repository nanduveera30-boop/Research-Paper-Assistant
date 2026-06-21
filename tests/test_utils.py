def test_prompts_content():
    from utils.prompts import QA_PROMPT, SUMMARY_PROMPT

    assert QA_PROMPT is not None
    assert SUMMARY_PROMPT is not None
    assert "question" in QA_PROMPT.lower() or "context" in QA_PROMPT.lower()
    assert (
        "summary" in SUMMARY_PROMPT.lower()
        or "summarize" in SUMMARY_PROMPT.lower()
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
