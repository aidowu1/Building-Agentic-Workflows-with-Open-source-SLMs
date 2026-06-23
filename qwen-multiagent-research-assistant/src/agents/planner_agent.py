# agents/planner_agent.py

from typing import Dict
from pathlib import Path
import sys

class PlannerAgent:

    def determine_theme(
        self,
        query: str
    ) -> str:

        query = query.lower()

        if "stock" in query:
            return "finance"

        if "health" in query:
            return "healthcare"

        if "ai" in query:
            return "ai"

        return "engineering"

    def plan(
        self,
        query: str
    ) -> Dict:

        return {
            "theme":
            self.determine_theme(query)
        }