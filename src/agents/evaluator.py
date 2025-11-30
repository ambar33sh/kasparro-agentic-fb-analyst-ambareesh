# src/agents/evaluator.py
from src.llm_engine import LLMEngine

class EvaluatorAgent:
    def __init__(self, cfg):
        self.cfg = cfg
        self.llm = LLMEngine(cfg)

    def validate(self, insight_list, data_summary):
        validated = []
        for insight in insight_list:
            # Numeric re-checks:
            metric = insight['evidence']['metric']
            expected_delta = insight['evidence'].get('delta_pct')
            actual_delta = data_summary['deltas'].get(metric + "_change") if metric + "_change" in data_summary['deltas'] else data_summary['deltas'].get('roas_change')

            # pass/fail heuristic
            pass_check = True
            reason = "Data supports the claim."
            if expected_delta is None or actual_delta is None:
                pass_check = False
                reason = "Missing comparison data"
            else:
                # difference tolerance 0.15 (15% absolute)
                if abs(actual_delta - expected_delta) > 0.15:
                    pass_check = False
                    reason = f"Claimed delta {expected_delta} differs from actual delta {actual_delta}"

            mock_response = {
                "validation_status": "PASS" if pass_check else "FAIL",
                "checks": [{"metric": metric, "expected": expected_delta, "actual": actual_delta, "pass": pass_check}],
                "confidence_in_validation": 0.9 if pass_check else 0.6
            }

            response = self.llm.generate(
                prompt_template="prompts\\evaluator_prompt.md",
                variables={"hypothesis": insight, "deltas": data_summary['deltas']},
                mock_response_json=mock_response,
                agent_name="evaluator_agent"
            )
            validated.append({"insight": insight, "validation": response})
        return validated
