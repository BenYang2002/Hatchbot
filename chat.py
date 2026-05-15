import os
from dotenv import load_dotenv
load_dotenv()

from indexing.embeddings.collection import EmbeddingCollection
from indexing.vector_store.pinecone_store import PineconeVectorStore
from answering.retriever import Retriever
from answering.genarator import Genarator


def main():
    collection = EmbeddingCollection()
    vector_store = PineconeVectorStore(api_key=os.environ["PINECONE_API_KEY"])

    for embedder in collection.get_embedder():
        vector_store.setup(embedder)

    retriever = Retriever(embedders=collection, vector_store=vector_store)
    generator = Genarator(retriever=retriever)

    print("Ask a question (type 'exit' to quit):")
    while True:
        question = input("> ").strip()
        if question.lower() == "exit":
            break
        if not question:
            continue
        answer = generator.generate(question)
        print(f"\n{answer}\n")


if __name__ == "__main__":
    main()
