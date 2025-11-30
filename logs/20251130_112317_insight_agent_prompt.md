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
{"current": {"spend": 1810.0, "revenue": 9050.0, "roas": 5.0, "ctr": 0.0101, "cpm": 9.16}, "previous": {"spend": 330.0, "revenue": 700.0, "roas": 2.1212, "ctr": 0.0075, "cpm": 7.59}, "deltas": {"roas_change": 1.3572, "ctr_change": 0.3467, "spend_change": 4.4848}, "worst_campaign": {"campaign_name": "Kids Underwear_campaign", "spend": 50, "roas": 2.0}, "low_ctr_campaigns": [{"campaign_name": "Kids Underwear_campaign", "ctr": 0.005, "impressions": 8000, "clicks": 40}, {"campaign_name": "Men Boxers_campaign", "ctr": 0.0077, "impressions": 43000, "clicks": 330}, {"campaign_name": "New Launch_campaign", "ctr": 0.01, "impressions": 70000, "clicks": 700}, {"campaign_name": "Women Sports Bras_campaign", "ctr": 0.012, "impressions": 76500, "clicks": 920}]}