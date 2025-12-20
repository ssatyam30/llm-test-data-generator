import json
from src.llm_client import LLMClient
from src.prompt_templates import api_test_data_prompt

class TestDataGenerator:

    def __init__(self):
        self.llm = LLMClient()

    def generate(self, api_name: str, fields: list):
        prompt = api_test_data_prompt(api_name, fields)
        response = self.llm.generate(prompt)
        return json.loads(response)
