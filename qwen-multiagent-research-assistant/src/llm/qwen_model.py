# llm/qwen_model.py

from transformers import (
    AutoTokenizer,
    AutoModelForCausalLM,
    pipeline
)

import torch


class QwenModel:

    def __init__(
        self,
        model_name: str = "Qwen/Qwen2.5-7B-Instruct"
    ) -> None:

        self.tokenizer = AutoTokenizer.from_pretrained(
            model_name
        )

        self.model = AutoModelForCausalLM.from_pretrained(
            model_name,
            torch_dtype=torch.float16,
            device_map="auto"
        )

        self.pipeline = pipeline(
            task="text-generation",
            model=self.model,
            tokenizer=self.tokenizer,
            max_new_tokens=2048,
            temperature=0.3
        )

    def generate(self, prompt: str) -> str:

        result = self.pipeline(prompt)

        return result[0]["generated_text"]