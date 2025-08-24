from .base import BaseClient
from google import genai
from google.genai import types

class GeminiClient(BaseClient):
    def __init__(
        self,
        model: str = "gemini-pro",
        api_config: dict = None,
        max_requests_per_minute=200,
        request_window=60,
    ):
        super().__init__(model, api_config, max_requests_per_minute, request_window)
        self.client = genai.Client(api_key=self.api_config["GEMINI_API_KEY"])

    def list_models(self):
        print("Available Gemini Models:")
        for m in self.client.models.list():
            print(m.name)

    def _call(self, messages: str, **kwargs):
        response = self.client.models.generate_content(model=self.model, contents=messages)
        self._log_usage(messages)
        return response.text

    def _log_usage(self, messages):
        response = self.client.models.count_tokens(model=self.model, contents=messages)
        self.usage.prompt_tokens += response.total_tokens
        # The new API does not provide completion tokens, so we will leave it as 0.
        self.usage.completion_tokens += 0


    def get_request_length(self, messages):
        # Return the length of the request, which is used for traffic tracking.
        return 1

    def construct_message_list(
        self,
        prompt_list: list[str],
        system_role: str = "You are a helpful assistant designed to output JSON.",
    ):
        messages_list = []
        for prompt in prompt_list:
            if system_role:
                # The Gemini API doesn't have a system role in the same way as OpenAI.
                # The recommended way is to include system instructions at the start of the prompt.
                # I will prepend the system role to the prompt.
                prompt = system_role + "\n" + prompt
            messages_list.append(prompt)
        return messages_list
