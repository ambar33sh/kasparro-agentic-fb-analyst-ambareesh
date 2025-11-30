# src/agents/data_agent.py
import pandas as pd
from datetime import timedelta
import os

def safe_pct_change(curr, prev):
    try:
        if prev in (0, None):
            return None
        return round((curr - prev) / prev, 4)
    except Exception:
        return None

class DataAgent:
    def __init__(self, config):
        self.config = config
        path = config.get("data_csv", "data\\sample_fb_ads.csv")
        if not os.path.exists(path):
            raise FileNotFoundError(f"CSV not found at {path}")
        self.df = pd.read_csv(path)
        self.df['date'] = pd.to_datetime(self.df['date'])

    def get_performance_summary(self, lookback_days=7):
        max_date = self.df['date'].max()
        current_start = max_date - timedelta(days=lookback_days - 1)
        previous_start = current_start - timedelta(days=lookback_days)

        curr_df = self.df[(self.df['date'] >= current_start) & (self.df['date'] <= max_date)]
        prev_df = self.df[(self.df['date'] >= previous_start) & (self.df['date'] < current_start)]

        def calculate(df):
            spend = float(df['spend'].sum())
            impressions = int(df['impressions'].sum()) if not df.empty else 0
            clicks = int(df['clicks'].sum()) if not df.empty else 0
            revenue = float(df['revenue'].sum()) if not df.empty else 0.0
            roas = round((revenue / spend), 4) if spend > 0 else 0.0
            ctr = round((clicks / impressions), 4) if impressions > 0 else 0.0
            cpm = round((spend / impressions) * 1000, 2) if impressions > 0 else 0.0
            return {"spend": round(spend,2), "revenue": round(revenue,2), "roas": roas, "ctr": ctr, "cpm": cpm}

        curr_metrics = calculate(curr_df)
        prev_metrics = calculate(prev_df)

        deltas = {
            "roas_change": safe_pct_change(curr_metrics['roas'], prev_metrics['roas']),
            "ctr_change": safe_pct_change(curr_metrics['ctr'], prev_metrics['ctr']),
            "spend_change": safe_pct_change(curr_metrics['spend'], prev_metrics['spend'])
        }

        # worst campaign: highest spend but lowest roas (if no campaigns, return None)
        worst = None
        if not curr_df.empty:
            grp = curr_df.groupby('campaign_name').agg(spend=('spend','sum'), roas=('roas','mean')).reset_index()
            grp = grp.sort_values('roas', ascending=True)
            worst_row = grp.iloc[0].to_dict()
            worst = {"campaign_name": worst_row['campaign_name'], "spend": round(worst_row['spend'],2), "roas": round(worst_row['roas'],4)}

        # low-CTR campaigns (threshold example)
        low_ctr = []
        camp = curr_df.groupby('campaign_name').agg(impressions=('impressions','sum'), clicks=('clicks','sum'))
        for name, row in camp.iterrows():
            imps = int(row['impressions'])
            clks = int(row['clicks'])
            ctr = round(clks / imps, 4) if imps > 0 else 0.0
            if ctr < 0.02:
                low_ctr.append({"campaign_name": name, "ctr": ctr, "impressions": imps, "clicks": clks})

        summary = {
            "current": curr_metrics,
            "previous": prev_metrics,
            "deltas": deltas,
            "worst_campaign": worst,
            "low_ctr_campaigns": low_ctr,
            "raw_sample": curr_df.head(5).to_dict(orient="records")
        }
        return summary
