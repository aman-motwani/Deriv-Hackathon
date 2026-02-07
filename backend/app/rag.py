"""RAG (Retrieval-Augmented Generation) system using ChromaDB."""

import chromadb
from sentence_transformers import SentenceTransformer
import os
from pathlib import Path

# Initialize ChromaDB client (persistent storage)
CHROMA_DB_DIR = "./data/chroma"
os.makedirs(CHROMA_DB_DIR, exist_ok=True)

client = chromadb.PersistentClient(path=CHROMA_DB_DIR)

# Get or create collection
collection = client.get_or_create_collection(
    name="trading_docs",
    metadata={"hnsw:space": "cosine"}
)

# Load sentence transformer model (embedding model)
embedding_model = SentenceTransformer('all-MiniLM-L6-v2')


def load_documents_from_markdown():
    """Load all markdown documents from data/docs/ and embed them."""
    docs_dir = Path("./data/docs")
    docs_dir.mkdir(parents=True, exist_ok=True)
    
    documents = []
    md_files = list(docs_dir.glob("*.md"))
    
    for md_file in md_files:
        try:
            with open(md_file, "r", encoding="utf-8") as f:
                content = f.read()
                documents.append({
                    "id": md_file.stem,
                    "content": content,
                    "source": str(md_file)
                })
        except Exception as e:
            print(f"Error loading {md_file}: {e}")
    
    # Add to ChromaDB if documents exist
    if documents:
        for doc in documents:
            try:
                # Generate embedding
                embedding = embedding_model.encode(doc["content"]).tolist()
                
                # Add to collection
                collection.add(
                    ids=[doc["id"]],
                    documents=[doc["content"]],
                    embeddings=[embedding],
                    metadatas=[{"source": doc["source"]}]
                )
            except Exception as e:
                print(f"Error embedding {doc['id']}: {e}")
    
    return len(documents)


def query_rag(query_text: str, n_results: int = 3) -> list:
    """Query the RAG system to retrieve relevant documents."""
    try:
        # Generate embedding for query
        query_embedding = embedding_model.encode(query_text).tolist()
        
        # Query ChromaDB
        results = collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results,
            include=["documents", "metadatas", "distances"]
        )
        
        # Format results
        documents = []
        if results['documents'] and len(results['documents']) > 0:
            for i, doc in enumerate(results['documents'][0]):
                documents.append({
                    "content": doc,
                    "source": results['metadatas'][0][i]['source'] if results['metadatas'] else "unknown",
                    "similarity": 1 - results['distances'][0][i]  # Convert distance to similarity
                })
        
        return documents
    except Exception as e:
        print(f"RAG query error: {e}")
        return []


def add_document_to_rag(doc_id: str, content: str, source: str = "manual"):
    """Add a new document to the RAG system."""
    try:
        embedding = embedding_model.encode(content).tolist()
        collection.add(
            ids=[doc_id],
            documents=[content],
            embeddings=[embedding],
            metadatas=[{"source": source}]
        )
        return True
    except Exception as e:
        print(f"Error adding document: {e}")
        return False


# Initialize RAG on startup
def init_rag():
    """Initialize RAG system by loading markdown documents."""
    return load_documents_from_markdown()
