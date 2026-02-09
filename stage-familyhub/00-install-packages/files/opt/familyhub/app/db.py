import os
import sqlite3
from typing import Any, Dict, List, Optional, Tuple

DB_PATH = os.environ.get("FAMILYHUB_DB", "/opt/familyhub/data/familyhub.db")

def connect() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH, timeout=5)
    conn.row_factory = sqlite3.Row
    return conn

def q(sql: str, params: Tuple[Any, ...] = ()) -> List[sqlite3.Row]:
    conn = connect()
    try:
        cur = conn.execute(sql, params)
        return cur.fetchall()
    finally:
        conn.close()

def one(sql: str, params: Tuple[Any, ...] = ()) -> Optional[sqlite3.Row]:
    conn = connect()
    try:
        cur = conn.execute(sql, params)
        return cur.fetchone()
    finally:
        conn.close()

def exec(sql: str, params: Tuple[Any, ...] = ()) -> None:
    conn = connect()
    try:
        conn.execute(sql, params)
        conn.commit()
    finally:
        conn.close()

def setting_get(key: str, default: str = "") -> str:
    row = one("SELECT value FROM settings WHERE key=?", (key,))
    return row["value"] if row else default

def setting_set(key: str, value: str) -> None:
    exec(
        "INSERT INTO settings(key,value) VALUES(?,?) "
        "ON CONFLICT(key) DO UPDATE SET value=excluded.value",
        (key, value),
    )

def log(source: str, message: str, level: str = "info") -> None:
    exec("INSERT INTO logs(level, source, message) VALUES(?,?,?)", (level, source, message))
