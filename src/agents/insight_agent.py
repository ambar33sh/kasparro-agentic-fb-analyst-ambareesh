# src/agents/insight_agent.py
from src.llm_engine import LLMEngine

class InsightAgent:
    def __init__(self, cfg):
        self.cfg = cfg
        self.llm = LLMEngine(cfg)

    def generate_insight(self, summary):
        # Build variables for prompt injection
        variables = {
            "current": summary['current'],
            "previous": summary['previous'],
            "deltas": summary['deltas'],
            "worst_campaign": summary['worst_campaign'],
            "low_ctr_campaigns": summary['low_ctr_campaigns']
        }

        # Choose primary driver heuristic for mock response (data-driven)
        ctr_delta = summary['deltas']['ctr_change'] if summary['deltas']['ctr_change'] is not None else 0
        roas_delta = summary['deltas']['roas_change'] if summary['deltas']['roas_change'] is not None else 0

        if ctr_delta is not None and ctr_delta < -0.1:
            primary_driver = "Creative Fatigue"
            confidence = 0.85
            evidence_metric = {"metric":"ctr","current":summary['current']['ctr'],"previous":summary['previous']['ctr'] if summary['previous'] else None,"delta_pct":ctr_delta}
        elif roas_delta is not None and roas_delta < -0.05:
            primary_driver = "ROAS drop due to spend inefficiency/competition"
            confidence = 0.7
            evidence_metric = {"metric":"roas","current":summary['current']['roas'],"previous":summary['previous']['roas'],"delta_pct":roas_delta}
        else:
            primary_driver = "No clear single-driver detected"
            confidence = 0.5
            evidence_metric = {"metric":"roas","current":summary['current']['roas'],"previous":summary['previous']['roas'],"delta_pct":roas_delta}

        mock_response = [
            {
                "hypothesis": f"Primary driver: {primary_driver}",
                "primary_driver": primary_driver,
                "evidence": evidence_metric,
                "confidence": confidence
            }
        ]

        response = self.llm.generate(
            prompt_template="prompts\\insight_prompt.md",
            variables=variables,
            mock_response_json=mock_response,
            agent_name="insight_agent"
        )
        return response
