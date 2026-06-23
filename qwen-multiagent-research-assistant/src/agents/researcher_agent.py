# agents/researcher_agent.py

from agents.base_agent import BaseAgent


class ResearcherAgent(BaseAgent):

    def __init__(
        self,
        llm,
        retriever
    ):
        self.llm = llm
        self.retriever = retriever

    def run(
        self,
        query: str,
        theme: str
    ) -> str:

        context = self.retriever.retrieve(
            theme=theme,
            query=query
        )

        prompt = f"""
        Research Question:
        {query}

        Retrieved Context:
        {context}

        Produce a comprehensive
        research summary.
        """

        return self.llm.generate(prompt)