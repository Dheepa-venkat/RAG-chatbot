import faiss
import numpy as np


def create_vector_store(embeddings):

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(
        np.array(embeddings).astype("float32")
    )

    return index


def search(index, query_embedding, k=2):

    distances, indices = index.search(
        np.array([query_embedding]).astype("float32"),
        k
    )

    return indices


if __name__ == "__main__":

    sample_embeddings = np.random.rand(
        5,
        384
    ).astype("float32")

    index = create_vector_store(
        sample_embeddings
    )

    query = np.random.rand(
        384
    ).astype("float32")

    result = search(
        index,
        query
    )

    print(result)