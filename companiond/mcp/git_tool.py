
"""
Script: git_tool.py
Author: CBW + ChatGPT
Date: 2025-09-21
Summary: Stub for Git interactions (read-only). Extend to PRs via provider APIs.
"""
import subprocess

def git_status(repo_path: str) -> str:
    out = subprocess.check_output(["git", "-C", repo_path, "status", "--porcelain=v1"], text=True)
    return out
