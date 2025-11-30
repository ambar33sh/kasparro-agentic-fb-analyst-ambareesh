# Role
You are an Evaluator that validates a hypothesis numerically.

# Input
Hypothesis: {hypothesis}
Data deltas: {deltas}

# Task
Check the hypothesis claims against provided deltas.
Return JSON:
{
  "validation_status": "PASS"|"FAIL",
  "checks": [{"metric":"ctr","expected":<num>,"actual":<num>,"pass":true}],
  "confidence_in_validation": float
}


VARIABLES:
{"hypothesis": {"hypothesis": "Primary driver: No clear single-driver detected", "primary_driver": "No clear single-driver detected", "evidence": {"metric": "roas", "current": 5.0, "previous": 2.1212, "delta_pct": 1.3572}, "confidence": 0.5}, "deltas": {"roas_change": 1.3572, "ctr_change": 0.3467, "spend_change": 4.4848}}