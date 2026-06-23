# ui/gradio_app.py

import gradio as gr


class ResearchAssistantUI:

    def __init__(
        self,
        execution_agent
    ):
        self.execution_agent = execution_agent

    def chat(
        self,
        message,
        history
    ):

        response = (
            self.execution_agent
            .execute(message)
        )

        return response

    def launch(self):

        interface = gr.ChatInterface(
            fn=self.chat,
            title="Multi-Agent Research Assistant"
        )

        interface.launch()