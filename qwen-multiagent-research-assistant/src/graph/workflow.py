# graph/workflow.py

from langgraph.graph import (
    StateGraph,
    END
)

from graph.state import AgentState


def build_workflow(
    planner,
    researcher,
    writer,
    editor
):

    workflow = StateGraph(
        AgentState
    )

    def planner_node(state):

        plan = planner.plan(
            state["user_query"]
        )

        state["theme"] = plan["theme"]

        return state

    def researcher_node(state):

        research = researcher.run(
            query=state["user_query"],
            theme=state["theme"]
        )

        state["research_context"] = research

        return state

    def writer_node(state):

        draft = writer.run(
            query=state["user_query"],
            context=state["research_context"]
        )

        state["draft_content"] = draft

        return state

    def editor_node(state):

        edited = editor.run(
            state["draft_content"]
        )

        state["edited_content"] = edited

        state["final_response"] = edited

        return state

    workflow.add_node(
        "planner",
        planner_node
    )

    workflow.add_node(
        "researcher",
        researcher_node
    )

    workflow.add_node(
        "writer",
        writer_node
    )

    workflow.add_node(
        "editor",
        editor_node
    )

    workflow.set_entry_point(
        "planner"
    )

    workflow.add_edge(
        "planner",
        "researcher"
    )

    workflow.add_edge(
        "researcher",
        "writer"
    )

    workflow.add_edge(
        "writer",
        "editor"
    )

    workflow.add_edge(
        "editor",
        END
    )

    return workflow.compile()