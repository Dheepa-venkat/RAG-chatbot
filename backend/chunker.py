def chunk_text(text, chunk_size=500):

    chunks = []

    for i in range(0, len(text), chunk_size):
        chunk = text[i:i + chunk_size]
        chunks.append(chunk)

    return chunks


if __name__ == "__main__":

    sample_text = """
    Artificial Intelligence is transforming industries.
    Machine Learning is a subset of AI.
    Deep Learning is a subset of Machine Learning.
    """ * 20

    chunks = chunk_text(sample_text)

    print(f"Total Chunks: {len(chunks)}")

    for i, chunk in enumerate(chunks):
        print(f"\nChunk {i+1}")
        print(chunk[:100])