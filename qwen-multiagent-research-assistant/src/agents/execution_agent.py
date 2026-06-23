# agents/execution_agent.py

class ExecutionAgent:

    def __init__(self, graph):

        self.graph = graph

    def execute(
        self,
        query: str
    ) -> str:

        result = self.graph.invoke(
            {
                "user_query": query
            }
        )

        return result["final_response"]