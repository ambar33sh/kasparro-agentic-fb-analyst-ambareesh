# src/llm_engine.py
import os, json
from datetime import datetime

class LLMEngine:
    def __init__(self, config):
        self.model = config.get("model", "mock-gpt")
        self.log_dir = config.get("log_dir", "logs")
        os.makedirs(self.log_dir, exist_ok=True)

    def _ts(self):
        return datetime.now().strftime("%Y%m%d_%H%M%S")

    def generate(self, prompt_template, variables, mock_response_json=None, agent_name="llm"):
        # read prompt file
        try:
            with open(prompt_template, "r", encoding="utf-8") as f:
                raw_prompt = f.read()
        except FileNotFoundError:
            raw_prompt = "<PROMPT FILE MISSING>"

        # inject variables (safe: convert variables to strings where needed)
        try:
            populated = raw_prompt.format(**variables)
        except Exception:
            # best-effort representation
            populated = raw_prompt + "\n\nVARIABLES:\n" + json.dumps(variables, default=str)

        ts = self._ts()
        prompt_path = os.path.join(self.log_dir, f"{ts}_{agent_name}_prompt.md")
        with open(prompt_path, "w", encoding="utf-8") as f:
            f.write(populated)

        # produce response (mock or future real call)
        if self.model == "mock-gpt":
            response = mock_response_json if mock_response_json is not None else {"mock": True}
        else:
            # placeholder for real API call -> keep deterministic fallback
            response = mock_response_json if mock_response_json is not None else {"model":"real-not-configured"}

        resp_path = os.path.join(self.log_dir, f"{ts}_{agent_name}_response.json")
        with open(resp_path, "w", encoding="utf-8") as f:
            json.dump(response, f, indent=2, default=str)

        return response
