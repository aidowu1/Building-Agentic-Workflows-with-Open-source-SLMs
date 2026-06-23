from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain_huggingface import HuggingFaceEmbeddings
import sys
from pathlib import Path
from typing import List
import chromadb
import pandas as pd
from tqdm import tqdm

current_dir = Path(__file__).parent.parent
print("Current working directory:", current_dir)
sys.path.append(str(current_dir))

from config.settings import VECTOR_STORE_DIR, KNOWLEDGE_BASE_DIR, DOC_THEMES

class VectorBuilder:

    def __init__(self, persist_directory: str=VECTOR_STORE_DIR, doc_themes: List[str]=DOC_THEMES):
        self.persist_directory = persist_directory
        self.knowledge_base_dir = KNOWLEDGE_BASE_DIR
        self.doc_themes = doc_themes
        # self.embedding_model = OpenAIEmbeddings(model="text-embedding-3-small")
        self.embedding_model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
        self.vector_store = None

    def build_vectorstore(self, docs_path: str=KNOWLEDGE_BASE_DIR):
        for theme in tqdm(self.doc_themes, desc="Processing Themes"):
            theme_path = f"{self.knowledge_base_dir}/{theme}"    

            # Standardise collection name rules (Chroma requires lowercase, alphanumeric, hyphens, 3-63 chars)
            #collection_name = theme.lower().replace("_", "-").strip()
            collection_name = f"{theme}"
        
            print(f"--- Processing Theme: '{theme}' -> Chroma Collection: '{collection_name}' ---")
            
            # 1. Load PDFs from the specified directory
            loader = PyPDFDirectoryLoader(theme_path)
            docs = loader.load()

            # 2. Split documents into chunks for semantic search
            text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
            chunks = text_splitter.split_documents(docs)
            
            # 3. Optional: Add metadata so the chunk inherently knows its root theme
            for chunk in chunks:
                chunk.metadata["theme"] = theme
            
            print(f" Generated {len(chunks)} text chunks. Vectorising into Chroma...")
        

            # 3. Create vector embeddings and store them in ChromaDB
            self.vector_store = Chroma.from_documents(
                documents=chunks,
                embedding=self.embedding_model,
                collection_name=collection_name,
                persist_directory=self.persist_directory
            )
            
            print(f" Successfully saved to collection '{collection_name}'.\n")

        print("=== MULTI-THEME INGESTION COMPLETE ===")
        print(f"All collections saved inside: {self.persist_directory}")
        
    @staticmethod
    def retrieve_vectorstore(collection_name: str, persist_directory: str=VECTOR_STORE_DIR) -> pd.DataFrame:
        # 1. Initialize the native PersistentClient
        client = chromadb.PersistentClient(path=persist_directory)
        
        try:
            # 2. Get the specific collection
            collection = client.get_collection(name=collection_name)
        except ValueError:
            print(f"Collection '{collection_name}' not found in {persist_directory}.")
            return None

        # 3. Fetch all records from the collection
        # Passing empty includes defaults to fetching documents, metadatas, and ids
        results = collection.get(
            include=["documents", "metadatas", "embeddings"]  # Add "embeddings" if you want to see the vectors
        )

        # 4. Check if the collection is empty
        if not results["ids"]:
            print(f"The collection '{collection_name}' is empty.")
            return None

        # 5. Build the Pandas DataFrame
        df = pd.DataFrame({
            "id": results["ids"],
            "document": results["documents"],
            "metadata": results["metadatas"],
            "embedding": [",".join(str(x) for x in m) for m in results["embeddings"]]  # This will be a list of floats
        })
        
        return df
        
