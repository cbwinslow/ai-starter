
"""
Script: brain.py
Author: CBW + ChatGPT
Date: 2025-09-21
Summary: Minimal agent placeholder. In production, route through LiteLLM/Ollama and tools.
"""
from typing import Dict

def explain_cpu_spike(sample: Dict) -> str:
    """Given a tiny sample of Prometheus data, produce a simple explanation.
    This is a placeholder for a real LLM call.
    """
    try:
        res = sample.get("data", {}).get("result", [])
        if not res:
            return "No CPU metrics returned; the system may be idle or the query window too small."
        return "Observed CPU activity. For full analysis, wire this to the model router and fetch related logs."
    except Exception as e:
        return f"Error analyzing sample: {e}"
