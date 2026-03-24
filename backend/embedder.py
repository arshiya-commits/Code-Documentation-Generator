import chromadb
from sentence_transformers import SentenceTransformer

# Free embedding model (downloads once, runs locally)
model = SentenceTransformer("all-MiniLM-L6-v2")
client = chromadb.Client()

def embed_and_store(chunks: list, collection_name: str = "code_docs"):
    collection = client.get_or_create_collection(collection_name)
    
    texts = [c["text"] for c in chunks]
    ids = [c["chunk_id"] for c in chunks]
    sources = [c["source"] for c in chunks]

    embeddings = model.encode(texts).tolist()

    collection.add(
        documents=texts,
        embeddings=embeddings,
        ids=ids,
        metadatas=[{"source": s} for s in sources]
    )
    return collection