
"""
Script: postgres_tool.py
Author: CBW + ChatGPT
Date: 2025-09-21
Summary: Parameterized Postgres queries for safe reads and writes.
"""
from ..memory.db import DB

class PgTool:
    def __init__(self, dsn: str):
        self.db = DB(dsn)

    def exec(self, sql: str, params=None):
        with self.db.conn() as c:
            with c.cursor() as cur:
                cur.execute(sql, params or ())
                if cur.description:
                    return cur.fetchall()
                c.commit()
                return []
