import os
from dotenv import load_dotenv
load_dotenv()
from pipeline import ingest
from indexing.embeddings.collection import EmbeddingCollection
from indexing.vector_store.pinecone_store import PineconeVectorStore


def main():
    collection = EmbeddingCollection()
    vector_store = PineconeVectorStore(api_key=os.environ["PINECONE_API_KEY"])

    for embedder in collection.get_embedder():
        vector_store.setup(embedder)

    ingest(
        "https://www.avma.org/resources-tools/animal-health-and-welfare/animal-health/avian-influenza",
        pinecone_store=vector_store,
    )


if __name__ == "__main__":
    main()