# agents/editor_agent.py

from agents.base_agent import BaseAgent


class EditorAgent(BaseAgent):

    def run(
        self,
        draft: str
    ) -> str:

        prompt = f"""
        Critique and improve:

        {draft}

        Improve:

        - clarity
        - academic style
        - consistency
        - technical accuracy

        Return only the improved draft.
        """

        return self.llm.generate(prompt)