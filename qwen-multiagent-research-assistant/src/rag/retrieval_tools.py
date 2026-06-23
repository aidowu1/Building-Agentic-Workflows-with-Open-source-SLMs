# rag/retrieval_tools.py

from langchain_chroma import Chroma


class ThematicRetriever:

    def __init__(
        self,
        chroma_manager
    ):

        self.chroma_manager = chroma_manager

    def retrieve(
        self,
        theme: str,
        query: str,
        k: int = 6
    ) -> str:

        vectorstore = (
            self.chroma_manager
            .get_vectorstore(theme)
        )

        docs = vectorstore.similarity_search(
            query=query,
            k=k
        )

        return "\n\n".join(
            d.page_content
            for d in docs
        )