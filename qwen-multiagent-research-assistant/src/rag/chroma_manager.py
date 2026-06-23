# rag/chroma_manager.py

from pathlib import Path
import sys
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

current_dir = Path(__file__).parent.parent
print("Current working directory:", current_dir)
sys.path.append(str(current_dir))

from config.settings import VECTOR_STORE_DIR, KNOWLEDGE_BASE_DIR


class ChromaManager:

    def __init__(self, persist_directory: str=VECTOR_STORE_DIR):

        self.embedding_model = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

        self.persist_directory = persist_directory

    def get_vectorstore(
        self,
        collection_name: str
    ) -> Chroma:

        return Chroma(
            collection_name=collection_name,
            embedding_function=self.embedding_model,
            persist_directory=self.persist_directory
        )