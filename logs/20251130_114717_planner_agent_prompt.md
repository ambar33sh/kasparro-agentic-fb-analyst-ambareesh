# Role
You are an expert Facebook Ads Analyst.

# Context
Current metrics: {current}
Previous metrics: {previous}
Deltas: {deltas}
Worst campaign: {worst_campaign}
Low CTR campaigns: {low_ctr_campaigns}

# Task
Identify top drivers for a ROAS drop, using the data above.

# Reasoning (Think -> Analyze -> Conclude)
1. Think: which metrics show major change (CTR, ROAS, CPM, spend)
2. Analyze: compare deltas, check worst campaign and low CTRs
3. Conclude: output JSON array of hypotheses

# Output JSON schema
[
  {
    "hypothesis": "string",
    "primary_driver": "string",
    "evidence": {"metric": "string", "current": float, "previous": float, "delta_pct": float},
    "confidence": float
  }
]


VARIABLES:
{"current": "planner_created"}