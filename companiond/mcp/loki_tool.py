
"""
Script: loki_tool.py
Author: CBW + ChatGPT
Date: 2025-09-21
Summary: Simple LogQL query helper for Loki (instant query).
"""
import requests

def logql_query(base_url: str, query: str, limit: int = 100):
    resp = requests.get(f"{base_url}/loki/api/v1/query", params={"query": query, "limit": limit}, timeout=10)
    resp.raise_for_status()
    return resp.json()
