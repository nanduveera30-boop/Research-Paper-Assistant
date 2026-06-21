def test_basic():
    assert True


def test_imports():
    from utils import multimedia, pdf_loader, prompts, rag, summarizer

    assert pdf_loader is not None
    assert rag is not None
    assert summarizer is not None
    assert multimedia is not None
    assert prompts is not None
