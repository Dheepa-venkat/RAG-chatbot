from embeddings import model
from vector_store import create_vector_store, search
import numpy as np


class RAGSystem:

    def __init__(self, chunks):

        print("\n========== RAG DEBUG ==========")
        print("Chunks received:", len(chunks))
        print(chunks)

        self.chunks = chunks

        if len(chunks) == 0:
            raise ValueError("No chunks were created. Cannot build RAG system.")

        self.embeddings = model.encode(chunks)

        print("Embeddings shape:", self.embeddings.shape)

        self.index = create_vector_store(
            self.embeddings
        )

        print("Vector store created successfully.")
        print("================================\n")

    def retrieve(self, question, k=2):

        query_embedding = model.encode(
            [question]
        )[0]

        indices = search(
            self.index,
            query_embedding,
            k
        )

        results = []

        for idx in indices[0]:
            results.append(
                self.chunks[idx]
            )

        return results


if __name__ == "__main__":

    chunks = [
        "Artificial Intelligence is transforming industries.",
        "Machine Learning is a subset of AI.",
        "Deep Learning is a subset of Machine Learning.",
        "Python is widely used for AI development."
    ]

    rag = RAGSystem(chunks)

    question = "What is Machine Learning?"

    results = rag.retrieve(question)

    print("\nRelevant Chunks:\n")

    for r in results:
        print("-", r)