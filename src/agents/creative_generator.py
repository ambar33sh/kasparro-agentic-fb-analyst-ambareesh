# src/agents/creative_generator.py
import pandas as pd
from src.llm_engine import LLMEngine
import os

class CreativeGenerator:
    def __init__(self, cfg):
        self.cfg = cfg
        self.llm = LLMEngine(cfg)
        data_path = cfg.get("data_csv", "data\\sample_fb_ads.csv")
        self.df = pd.read_csv(data_path)

    def generate(self, validations, summary):
        # pick inspiration creatives with roas >= threshold
        threshold = self.cfg.get("min_roas_inspiration", 3.0)
        insp = []
        if 'roas' in self.df.columns:
            insp = self.df[self.df['roas'] >= threshold]['creative_message'].dropna().unique().tolist()
        if not insp:
            # fallback to top CTR creatives
            self.df['ctr_calc'] = self.df['clicks'] / self.df['impressions']
            insp = self.df.sort_values('ctr_calc', ascending=False)['creative_message'].dropna().head(5).tolist()

        outputs = []
        for v in validations:
            insight = v['insight']
            campaign = insight.get('primary_driver', 'unknown_campaign')
            problem = insight.get('hypothesis', '')
            variables = {
                "inspiration_examples": insp,
                "campaign_name": campaign,
                "problem_description": problem
            }
            # produce mock creatives (simple rule-based variants)
            suggestions = []
            for i, ex in enumerate(insp[:3]):
                headline = f"{ex} — Now at a great price"
                body = ex if len(ex) <= 80 else ex[:80]
                cta = "Shop now"
                suggestions.append({"headline": headline, "body": body, "cta": cta})

            mock_response = {"campaign": campaign, "inspiration_examples": insp[:5], "suggestions": suggestions}

            response = self.llm.generate(
                prompt_template="prompts\\creative_prompt.md",
                variables=variables,
                mock_response_json=mock_response,
                agent_name="creative_generator"
            )
            outputs.append(response)
        return outputs
