# Kasparro Agentic FB Analyst Report

## Query

Analyze ROAS drop in last 7 days

## Summary (current vs previous)

```
{
  "current": {
    "spend": 1810.0,
    "revenue": 9050.0,
    "roas": 5.0,
    "ctr": 0.0101,
    "cpm": 9.16
  },
  "previous": {
    "spend": 330.0,
    "revenue": 700.0,
    "roas": 2.1212,
    "ctr": 0.0075,
    "cpm": 7.59
  },
  "deltas": {
    "roas_change": 1.3572,
    "ctr_change": 0.3467,
    "spend_change": 4.4848
  },
  "worst_campaign": {
    "campaign_name": "Kids Underwear_campaign",
    "spend": 50,
    "roas": 2.0
  },
  "low_ctr_campaigns": [
    {
      "campaign_name": "Kids Underwear_campaign",
      "ctr": 0.005,
      "impressions": 8000,
      "clicks": 40
    },
    {
      "campaign_name": "Men Boxers_campaign",
      "ctr": 0.0077,
      "impressions": 43000,
      "clicks": 330
    },
    {
      "campaign_name": "New Launch_campaign",
      "ctr": 0.01,
      "impressions": 70000,
      "clicks": 700
    },
    {
      "campaign_name": "Women Sports Bras_campaign",
      "ctr": 0.012,
      "impressions": 76500,
      "clicks": 920
    }
  ],
  "raw_sample": [
    {
      "date": "2025-11-24 00:00:00",
      "campaign_name": "Women Sports Bras_campaign",
      "adset_name": "B2",
      "spend": 300,
      "impressions": 25000,
      "clicks": 300,
      "ctr": 0.0128,
      "purchases": 8,
      "revenue": 1500,
      "roas": 5.0,
      "creative_type": "video",
      "creative_message": "High-support sports bras",
      "audience_type": "females_18-35",
      "platform": "facebook",
      "country": "IN"
    },
    {
      "date": "2025-11-25 00:00:00",
      "campaign_name": "Women Sports Bras_campaign",
      "adset_name": "B2",
      "spend": 320,
      "impressions": 26000,
      "clicks": 310,
      "ctr": 0.0121,
      "purchases": 9,
      "revenue": 1700,
      "roas": 5.31,
      "creative_type": "video",
      "creative_message": "High-support sports bras",
      "audience_type": "females_18-35",
      "platform": "facebook",
      "country": "IN"
    },
    {
      "date": "2025-11-26 00:00:00",
      "campaign_name": "Kids Underwear_campaign",
      "adset_name": "C3",
      "spend": 50,
      "impressions": 8000,
      "clicks": 40,
      "ctr": 0.0051,
      "purchases": 1,
      "revenue": 100,
      "roas": 2.0,
      "creative_type": "image",
      "creative_message": "Soft kids underwear",
      "audience_type": "parents",
      "platform": "facebook",
      "country": "IN"
    },
    {
      "date": "2025-11-27 00:00:00",
      "campaign_name": "Men Boxers_campaign",
      "adset_name": "A1",
      "spend": 160,
      "impressions": 21000,
      "clicks": 170,
      "ctr": 0.0081,
      "purchases": 5,
      "revenue": 530,
      "roas": 3.31,
      "creative_type": "image",
      "creative_message": "Comfy men boxers - buy now!",
      "audience_type": "males_18-35",
      "platform": "facebook",
      "country": "IN"
    },
    {
      "date": "2025-11-28 00:00:00",
      "campaign_name": "New Launch_campaign",
      "adset_name": "D4",
      "spend": 500,
      "impressions": 70000,
      "clicks": 700,
      "ctr": 0.0142,
      "purchases": 20,
      "revenue": 3000,
      "roas": 6.0,
      "creative_type": "video",
      "creative_message": "New premium boxers!",
      "audience_type": "broad",
      "platform": "facebook",
      "country": "IN"
    }
  ]
}
```

## Insights & Validations

[
  {
    "insight": {
      "hypothesis": "Primary driver: No clear single-driver detected",
      "primary_driver": "No clear single-driver detected",
      "evidence": {
        "metric": "roas",
        "current": 5.0,
        "previous": 2.1212,
        "delta_pct": 1.3572
      },
      "confidence": 0.5
    },
    "validation": {
      "validation_status": "PASS",
      "checks": [
        {
          "metric": "roas",
          "expected": 1.3572,
          "actual": 1.3572,
          "pass": true
        }
      ],
      "confidence_in_validation": 0.9
    }
  }
]