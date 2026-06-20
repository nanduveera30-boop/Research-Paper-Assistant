from langchain_core.documents.base import Document


def create_text_document(file_bytes, filename):
    if isinstance(file_bytes, str):
        file_bytes = file_bytes.encode("utf-8")

    try:
        text = file_bytes.decode("utf-8")
    except UnicodeDecodeError:
        text = file_bytes.decode("latin-1", errors="ignore")

    return Document(page_content=text, metadata={"source": filename, "type": "text"})


def create_multimedia_documents(files):
    documents = []
    for file in files:
        filename = file.name
        content_type = file.type or filename.lower().rsplit(".", 1)[-1]
        kind = "unknown"

        if content_type.startswith("image") or filename.lower().endswith(
            (".png", ".jpg", ".jpeg", ".gif", ".bmp")
        ):
            kind = "image"
        elif content_type.startswith("audio") or filename.lower().endswith(
            (".mp3", ".wav", ".ogg", ".m4a")
        ):
            kind = "audio"
        elif content_type.startswith("video") or filename.lower().endswith(
            (".mp4", ".mov", ".webm", ".avi")
        ):
            kind = "video"

        metadata = {"source": filename, "type": kind}
        page_content = (
            f"Uploaded multimedia file {filename}. "
            f"Detected type: {kind}. "
            "This file is represented as contextual metadata in the retrieval index."
        )
        documents.append(Document(page_content=page_content, metadata=metadata))

    return documents


def preview_multimedia(file, container):
    file_bytes = None
    if hasattr(file, "getvalue"):
        file_bytes = file.getvalue()
    elif hasattr(file, "read"):
        file_bytes = file.read()

    if file_bytes is None:
        container.write(f"Unable to preview {file.name}")
        return "unknown"

    filename = file.name
    content_type = file.type or filename.lower().rsplit(".", 1)[-1]

    if isinstance(file_bytes, str):
        file_bytes = file_bytes.encode("utf-8")

    if content_type.startswith("image") or filename.lower().endswith(
        (".png", ".jpg", ".jpeg", ".gif", ".bmp")
    ):
        container.image(file_bytes, caption=filename, use_column_width=True)
        return "image"

    if content_type.startswith("audio") or filename.lower().endswith(
        (".mp3", ".wav", ".ogg", ".m4a")
    ):
        container.audio(file_bytes)
        return "audio"

    if content_type.startswith("video") or filename.lower().endswith(
        (".mp4", ".mov", ".webm", ".avi")
    ):
        container.video(file_bytes)
        return "video"

    container.write(f"Preview not available for {filename}")
    return "unknown"
