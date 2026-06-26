# Building-Agentic-Workflows-with-Open-source-SLMs
**A number of projects used to demonstrate the use of open source SLMs such as Qwen 2.5 7B to develop agentic workflows**

The projects include:
- __qwen-simple-chatbot__: Includes 4 notebooks that are used to demonstate the use SLMs to power simple Chatbots
- __qwen-multiagent-research-assistant__: Is a multi-agent workflow reearch assistance chatbot

**Multi-agent Research Assistant High Level Architecture**

```mermaid
flowchart TD
    UI[Gradio UI] --> EA[Execution Agent\nReceives user request\nInvokes LangGraph workflow\nStreams intermediate outputs]
    EA --> PA[Planner Agent\nTask decomposition\nAgent routing\nWorkflow orchestration]
    PA --> RA[Research Agent\nRAG Retrieval\nChromaDB\nPDF knowledge]
    PA --> WA[Writer Agent\nDraft generation\nAcademic writing]
    RA --> ED[Editor Agent\nCritique\nImprove draft\nFinal refinement]
    WA --> ED
    ED --> FR[Final Response]
```

**Agentic Workflow**

```mermaid
flowchart TD
    P[Planner] --> R[Researcher] --> W[Writer] --> E[Editor Critique]
    E -->|score < threshold| W
    E -->|score >= threshold| F[Final]
```
