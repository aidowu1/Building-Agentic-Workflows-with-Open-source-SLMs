# Building-Agentic-Workflows-with-Open-source-SLMs
**A number of projects used to demonstrate the use of open source SLMs such as Qwen 2.5 7B to develop agentic workflows**

The projects include:
- __qwen-simple-chatbot__: Includes 4 notebooks that are used to demonstate the use SLMs to power simple Chatbots
- __qwen-muliagent-research-assistant__: Is a multi-agent workflow reearch assistance chatbot

**Multi-agent Research Assistant High Level Architecture**

+-----------------------------------------------------+
|                    Gradio UI                         |
+------------------------+----------------------------+
                         |
                         v
+-----------------------------------------------------+
|                 Execution Agent                      |
|  - Receives user request                             |
|  - Invokes LangGraph workflow                        |
|  - Streams intermediate outputs                      |
+------------------------+----------------------------+
                         |
                         v
+-----------------------------------------------------+
|                  Planner Agent                       |
|  - Task decomposition                                |
|  - Agent routing                                     |
|  - Workflow orchestration                            |
+----------+---------------------+--------------------+
           |                     |
           |                     |
           v                     v
+------------------+    +-----------------------+
| Research Agent   |    | Writer Agent          |
| - RAG Retrieval  |--->| - Draft generation    |
| - ChromaDB       |    | - Academic writing    |
| - PDF knowledge  |    +-----------+-----------+
+--------+---------+                |
         |                          v
         |                +----------------------+
         +--------------->| Editor Agent         |
                          | - Critique           |
                          | - Improve draft      |
                          | - Final refinement   |
                          +----------+-----------+
                                     |
                                     v
                           Final Response


**Agentic Workflow**

Planner
   |
   v
Researcher
   |
   v
Writer
   |
   v
Editor Critique
   |
   +---- score < threshold ----+
   |                           |
   |                           v
   +--------- Writer Revision <-+
   |
   v
Final
