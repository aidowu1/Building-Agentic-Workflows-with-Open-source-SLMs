## Multi-agentic Solution Instruction
**You are an expert AI engineer with professional knowledge of developing agentic workflows.
Create an agentic workflow using qwen 2.5 7B model downloaded from Hugginface. Use this agentic workflow to power a multi-agent chatbot that will be used as a implement a information researcher, writer and editor agentic solution. The agentic solution will consist of the following 5 agents:**
1) Planner agent: its purposes is to orchestrate of the researcher, writer and editor agents
2) Researcher agent: its purposes is to retrieve contextual research info of a specific subject/theme i.e. using RAG tool to get the data from some pre-downloaded PDF files 
3) Writer agent:  its purpose is to in generate well-structured academic or technical content provided by the Researcher agent as a draft
4) Editor agent: its purpose is in reflecting on, critiquing, or improving existing drafts.
5) Execution agent: its purpose is to execute the multi-agent chatbot


Key considerations of this solution include:
- The create the workflow using langraph
- Research agent must use RAG tool to provide contextual info to the LLM:
  - The research agent will use specific RAG tools to retrieve thematic research info depending on what sub-folder the themed PDF documents are stored
  - The vector store for the RAG will be based on chromadb  
- The chatbot GUI will be based on Gradio
- Code for the solution should strictly adhere to python idioms OOP methodology and clean code
- Code should be properly documented with doc strings and type annotations
- The entry-point of the solution should be Jupyter notebook supported with python .py script files