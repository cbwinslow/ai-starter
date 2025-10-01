
from fastapi import APIRouter, Depends
from ..config import load_config, AppCfg
from ..mcp.prometheus_tool import promql_query

router = APIRouter()

def get_cfg() -> AppCfg:
    return load_config()

@router.get("/incidents/cpu_spike")
def cpu_spike(window: str = "5m", cfg: AppCfg = Depends(get_cfg)):
    # Demo: fetch average CPU usage as an example "spike" probe
    q = f"avg(rate(node_cpu_seconds_total[ {window} ]))"
    data = promql_query(cfg.telemetry.prometheus.url, q)
    return {"query": q, "result": data}
