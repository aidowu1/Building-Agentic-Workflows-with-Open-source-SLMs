import os

KNOWLEDGE_BASE_DIR = "./docs"
VECTOR_STORE_DIR = f"{KNOWLEDGE_BASE_DIR}/chroma_db"

# os.makedirs(KNOWLEDGE_BASE_DIR, exist_ok=True)
os.makedirs(VECTOR_STORE_DIR, exist_ok=True)

DOC_THEMES = ["finance", "healthcare", "engineering","artificial_intelligence"]