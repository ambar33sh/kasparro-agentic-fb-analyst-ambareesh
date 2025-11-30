# src/agents/planner.py
import re
from src.llm_engine import LLMEngine

class PlannerAgent:
    def __init__(self, cfg):
        self.cfg = cfg
        self.llm = LLMEngine(cfg)

    def create_plan(self, user_query):
        # Basic parsing for lookback (e.g., "7 days")
        m = re.search(r"(\d+)\s*day", user_query)
        lookback = int(m.group(1)) if m else self.cfg.get("lookback_days", 7)

        plan = {
            "goal": user_query,
            "steps": [
                {"id": 1, "agent": "DataAgent", "action": "get_performance_summary", "params": {"lookback": lookback}},
                {"id": 2, "agent": "InsightAgent", "action": "generate_insight", "input_from_step": 1},
                {"id": 3, "agent": "EvaluatorAgent", "action": "validate", "input_from_step": 2},
                {"id": 4, "agent": "CreativeGenerator", "action": "generate_alternatives", "input_from_step": 3}
            ],
            "reasoning": f"User query includes lookback={lookback}; running DataAgent for last {lookback} days to compute deltas."
        }
        # log via llm engine (lightweight record)
        self.llm.generate(prompt_template="prompts\\insight_prompt.md", variables={"current": "planner_created"}, mock_response_json={"plan": plan}, agent_name="planner_agent")
        return plan
