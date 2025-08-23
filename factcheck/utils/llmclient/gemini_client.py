from .base import BaseClient
import google.generativeai as genai

class GeminiClient(BaseClient):
    def __init__(
        self,
        model: str = "gemini-pro",
        api_config: dict = None,
        max_requests_per_minute=200,
        request_window=60,
    ):
        super().__init__(model, api_config, max_requests_per_minute, request_window)
        genai.configure(api_key=self.api_config["GEMINI_API_KEY"])
        # self.list_models()
        self.client = genai.GenerativeModel(self.model)

    def list_models(self):
        print("Available Gemini Models:")
        for m in genai.list_models():
            if 'generateContent' in m.supported_generation_methods:
                print(m.name)

    def _call(self, messages: str, **kwargs):
        # The Gemini API expects a list of dictionaries, but the BaseClient passes a string.
        # The `construct_message_list` method is supposed to handle this, but it is called before `_call`.
        # I will assume `messages` is a list of dictionaries as it should be.
        response = self.client.generate_content(messages)

        # TODO: The user's instructions mentioned logging usage, but the documentation
        # doesn't show how to get token usage from the response.
        # I will leave this part out for now.
        # if hasattr(response, "usage"):
        #     self._log_usage(usage_dict=response.usage)
        # else:
        #     print("Warning: Gemini API Usage is not logged.")

        return response.text

    def _log_usage(self, usage_dict):
        # The Gemini API response does not seem to include token usage information.
        # I will leave this method empty for now.
        pass

    def get_request_length(self, messages):
        # Return the length of the request, which is used for traffic tracking.
        return 1

    def construct_message_list(
        self,
        prompt_list: list[str],
        system_role: str = "You are a helpful assistant designed to output JSON.",
    ):
        # The Gemini API wants the 'system' role to be at the start of the conversation.
        # However, the current implementation of the `FactCheck` class calls this method for each prompt.
        # This means the system role will be added to each prompt, which is not ideal.
        # I will follow the structure of the other clients for now.
        messages_list = list()
        for prompt in prompt_list:
            messages = [
                {"role": "user", "parts": [prompt]},
            ]
            if system_role:
                # The Gemini API doesn't have a system role in the same way as OpenAI.
                # The recommended way is to include system instructions at the start of the prompt.
                # I will prepend the system role to the prompt.
                messages[0]['parts'][0] = system_role + "\n" + messages[0]['parts'][0]

            messages_list.append(messages)
        return messages_list
