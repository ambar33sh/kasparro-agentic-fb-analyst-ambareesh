# tests/test_data_agent.py
import tempfile, os, pandas as pd
from src.agents.data_agent import DataAgent
import yaml

def test_get_performance_summary():
    cfg = {"data_csv":"data\\sample_fb_ads.csv"}
    da = DataAgent(cfg)
    summary = da.get_performance_summary(7)
    assert "current" in summary and "previous" in summary and "deltas" in summary
