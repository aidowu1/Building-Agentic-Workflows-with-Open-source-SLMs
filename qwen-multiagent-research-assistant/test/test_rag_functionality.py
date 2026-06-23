import sys
import os
from pathlib import Path

from IPython.display import display

current_dir = os.getcwd()

print("Current working directory:", current_dir)

sys.path.append(f"{current_dir}/src")      
from rag.chroma_manager import ChromaManager
from rag.vector_builder import VectorBuilder
from rag.retrieval_tools import ThematicRetriever

def test_vectorstore_creation():
    # Initialize the VectorBuilder
    vector_builder = VectorBuilder()

    # Build the vector store
    vector_builder.build_vectorstore()

    # Check if the vector store is created and has the expected number of chunks
    assert vector_builder.vector_store is not None, "Vector store was not created."
    assert len(vector_builder.vector_store.get()) > 0, "No chunks were stored in the vector store."
    print("Vector store creation test passed.")
    
def test_vectorstore_retrieval_as_dataframe():
    # Retrieve the vector store for a specific theme
    collection_name = "finance"  # Example theme
    vector_store_df = VectorBuilder.retrieve_vectorstore(collection_name=collection_name)

    # Check if the retrieved vector store is not None and has the expected number of chunks
    assert vector_store_df is not None, f"Vector store for collection '{collection_name}' was not retrieved."
    assert vector_store_df.shape[0] > 0, f"No chunks were stored in the vector store for collection '{collection_name}'."
    display(vector_store_df.head())
    print("Vector store retrieval test passed.")
    
def test_vectorstore_retrieval():
    chroma_manager = ChromaManager()
    # Retrieve the vector store for a specific theme
    collection_name = "finance"  # Example theme
    vectorstore = chroma_manager.get_vectorstore(collection_name=collection_name)
    
    assert vectorstore is not None, f"Vector store for collection '{collection_name}' was not retrieved."
    print("Vector store retrieval test passed.")
    
def test_thematic_vectorstore_retrieval():
    chroma_manager = ChromaManager()
    thematic_retriever = ThematicRetriever(chroma_manager=chroma_manager)
    
    # Retrieve the vector store for a specific theme
    collection_name = "finance"  # Example theme
    query = "What are the latest trends in use of deep learning for asset allocation in finance?"
    results = thematic_retriever.retrieve(theme=collection_name, query=query, k=3)
    assert results is not None, f"Vector store for collection '{collection_name}' was not retrieved."
    print(f"Retrieved results for query '{query}':\n{results}")
    

if __name__ == "__main__":
    # test_vectorstore_creation()
    test_vectorstore_retrieval_as_dataframe()
    test_vectorstore_retrieval()
    test_thematic_vectorstore_retrieval()
    