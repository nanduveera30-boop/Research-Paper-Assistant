def test_basic():
    assert True


def test_imports():
    from utils import pdf_loader, rag, summarizer, multimedia, prompts

    assert pdf_loader is not None
    assert rag is not None
    assert summarizer is not None
    assert multimedia is not None
    assert prompts is not None
