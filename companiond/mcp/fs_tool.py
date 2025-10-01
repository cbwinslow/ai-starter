
"""
Script: fs_tool.py
Author: CBW + ChatGPT
Date: 2025-09-21
Summary: Filesystem tool with policy-gated writes.

Functions:
  read_text(path)
  write_text(path, content, policy)
"""
from pathlib import Path
from typing import Optional
from ..policy import Policy
import os

def read_text(path: str, max_bytes: int = 1024 * 1024) -> str:
    p = Path(os.path.expanduser(path)).resolve()
    data = p.read_bytes()
    if len(data) > max_bytes:
        return data[:max_bytes].decode('utf-8', errors='ignore') + "\n...[truncated]"
    return data.decode("utf-8", errors="ignore")

def write_text(path: str, content: str, policy: Policy) -> dict:
    decision = policy.allow_write_path(path)
    if not decision.allowed:
        return {"ok": False, "reason": decision.reason}
    p = Path(os.path.expanduser(path)).resolve()
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
    return {"ok": True, "path": str(p)}
