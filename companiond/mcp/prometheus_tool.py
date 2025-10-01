
"""
Script: prometheus_tool.py
Author: CBW + ChatGPT
Date: 2025-09-21
Summary: Simple PromQL query helper against Prometheus HTTP API.
"""
import requests

def promql_query(base_url: str, query: str):
    resp = requests.get(f"{base_url}/api/v1/query", params={"query": query}, timeout=10)
    resp.raise_for_status()
    return resp.json()
