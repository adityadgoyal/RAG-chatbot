import json
from sentence_transformers import SentenceTransformer
from langchain_text_splitters import RecursiveCharacterTextSplitter
from kb.vector_store import save_faiss_index


def load_crawled_data(path="data/raw_pages.json"):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def prepare_documents(pages):
    documents = []
    for page in pages:
        combined_text = f"""
        Title: {page.get('title', '')}
        Headings: {' '.join(page.get('headings', []))}
        Content: {page.get('text', '')}
        """
        documents.append({
            "text": combined_text,
            "source": page.get("url", "")
        })
    return documents


def build_knowledge_base():
    pages = load_crawled_data()
    docs = prepare_documents(pages)

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=600,
        chunk_overlap=100
    )

    chunks = []
    metadatas = []

    for doc in docs:
        split_texts = splitter.split_text(doc["text"])
        for chunk in split_texts:
            chunks.append(chunk)
            metadatas.append({"source": doc["source"]})

    model = SentenceTransformer("all-MiniLM-L6-v2")
    embeddings = model.encode(chunks, show_progress_bar=True)

    save_faiss_index(embeddings, chunks, metadatas)

    print("✅ Knowledge base built successfully")
    print(f"Total chunks: {len(chunks)}")


if __name__ == "__main__":
    build_knowledge_base()
