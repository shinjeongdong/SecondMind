def chunk_text(
    text: str,
    chunk_size: int = 50,
    overlap: int = 10,
) -> list[str]:

    chunks = []

    step = chunk_size - overlap

    for i in range(
        0,
        len(text),
        step,
    ):
        chunks.append(
            text[i:i + chunk_size]
        )

    return chunks





