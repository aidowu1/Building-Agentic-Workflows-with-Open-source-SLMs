# agents/writer_agent.py

from agents.base_agent import BaseAgent


class WriterAgent(BaseAgent):

    def __init__(self, llm):

        self.llm = llm

    def run(
        self,
        query: str,
        context: str
    ) -> str:

        prompt = f"""
        Topic:
        {query}

        Research:
        {context}

        Produce a well-structured
        academic article with:

        - Abstract
        - Introduction
        - Discussion
        - Conclusion
        - References section
        """

        return self.llm.generate(prompt)