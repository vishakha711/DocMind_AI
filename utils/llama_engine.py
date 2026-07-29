"""
This module loads the Llama model using the Groq API.
The model is used for:
1. Summary Generation
2. Key Insights
3. Question Generation
4. Answer Generation
"""

import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage

# Load environment variables from .env
load_dotenv()

class LlamaEngine:
    def __init__(
        self,
        model_name: str = "llama-3.3-70b-versatile",
        temperature: float = 0.3,
    ):
        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise ValueError(
                "GROQ_API_KEY not found. Please add it to your .env file."
            )

        self.llm = ChatGroq(
            model=model_name,
            temperature=temperature,
            api_key=api_key,
        )

    def generate(self, prompt: str) -> str:
        response = self.llm.invoke(
            [HumanMessage(content=prompt)]
        )

        return response.content

    def structured_generate(self, prompt, output_schema):
        structured_llm = self.llm.with_structured_output(
            output_schema
        )

        return structured_llm.invoke(prompt)