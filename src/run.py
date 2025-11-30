# src/run.py
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import argparse, yaml, json, os
from src.agents.planner import PlannerAgent
from src.agents.data_agent import DataAgent
from src.agents.insight_agent import InsightAgent
from src.agents.evaluator import EvaluatorAgent
from src.agents.creative_generator import CreativeGenerator
from src.utils.logger import PipelineLogger

def load_config(path="config\\config.yaml"):
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

def main(query):
    cfg = load_config()
    os.makedirs(cfg["output_dir"], exist_ok=True)
    logger = PipelineLogger(cfg.get("log_dir", "logs"))

    planner = PlannerAgent(cfg)
    data_agent = DataAgent(cfg)
    insight_agent = InsightAgent(cfg)
    evaluator = EvaluatorAgent(cfg)
    creative_gen = CreativeGenerator(cfg)

    # 1) Plan
    plan = planner.create_plan(query)
    logger.log_step("planner", {"query": query}, plan)

    # 2) Data summary
    lookback = plan['steps'][0]['params']['lookback']
    summary = data_agent.get_performance_summary(lookback)
    logger.log_step("data_agent", {"lookback": lookback}, summary)

    # 3) Insights (LLM-driven mock)
    insights = insight_agent.generate_insight(summary)
    logger.log_step("insight_agent", {"summary_excerpt": summary.get('raw_sample',[])}, insights)

    # 4) Evaluator
    evaluations = evaluator.validate(insights, summary)
    logger.log_step("evaluator", {"insights": insights}, evaluations)

    # 5) Creative generator
    creatives = creative_gen.generate(evaluations, summary)
    logger.log_step("creative_generator", {"evaluations": evaluations}, creatives)

    # write reports
    out_dir = cfg["output_dir"]
    with open(os.path.join(out_dir, "insights.json"), "w", encoding="utf-8") as f:
        json.dump(insights, f, indent=2, default=str)
    with open(os.path.join(out_dir, "creatives.json"), "w", encoding="utf-8") as f:
        json.dump(creatives, f, indent=2, default=str)
    with open(os.path.join(out_dir, "report.md"), "w", encoding="utf-8") as r:
        r.write("# Kasparro Agentic FB Analyst Report\n\n")
        r.write("## Query\n\n")
        r.write(query + "\n\n")
        r.write("## Summary (current vs previous)\n\n")
        r.write("```\n")
        r.write(json.dumps(summary, indent=2, default=str))
        r.write("\n```\n\n")
        r.write("## Insights & Validations\n\n")
        r.write(json.dumps(evaluations, indent=2, default=str))

    print("Outputs written to", out_dir)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("query", type=str)
    args = parser.parse_args()
    main(args.query)
