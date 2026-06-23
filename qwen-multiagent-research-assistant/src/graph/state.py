# graph/state.py

from typing import TypedDict


class AgentState(TypedDict):
    user_query: str

    research_context: str

    draft_content: str

    edited_content: str

    final_response: str

    current_step: str