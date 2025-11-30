# src/utils/logger.py
import json, os
from datetime import datetime

class PipelineLogger:
    def __init__(self, log_dir="logs"):
        os.makedirs(log_dir, exist_ok=True)
        self.log_dir = log_dir

    def _ts(self):
        return datetime.now().strftime("%Y%m%d_%H%M%S")

    def log_step(self, agent_name, input_data, output_data):
        ts = self._ts()
        filename = f"{self.log_dir}\\{ts}_{agent_name}.json"
        entry = {
            "agent": agent_name,
            "timestamp": ts,
            "input": input_data,
            "output": output_data
        }
        with open(filename, "w", encoding="utf-8") as f:
            # The fix is here: default=str handles dates/timestamps automatically
            json.dump(entry, f, indent=2, default=str)
        return filename