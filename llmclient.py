import os

class LLMClient:
    """
    Wrapper class for LLM interaction.
    Replace mock_response() with real API calls when needed.
    """

    def generate(self, prompt: str) -> str:
        # MOCK response for safe GitHub upload
        return f"""
        {{
            "valid": ["user@test.com"],
            "invalid": ["user@", "test.com", "123@", ""],
            "boundary": ["a@b.c", "verylongemailaddress@testdomainexample.com"]
        }}
        """
