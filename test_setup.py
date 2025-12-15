from bs4 import BeautifulSoup
import requests
import faiss
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")
print("Embedding dim:", len(model.encode("hello")))
print("FAISS OK")
print("Setup successful ✅")
