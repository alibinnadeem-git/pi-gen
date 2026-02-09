import json
import time
from datetime import datetime
from db import q, dbexec, log

def now_hhmm() -> str:
    return datetime.now().strftime("%H:%M")

def execute_action(action: dict):
    atype = action.get("type")
    if atype == "task" and action.get("command") == "create":
        title = (action.get("title") or "").strip()
        assigned_to = action.get("assigned_to")
        if title:
            dbexec("INSERT INTO tasks(title,assigned_to,created_by) VALUES(?,?,1)", (title, assigned_to))
            log("automation", f"Created task: {title}")
    elif atype == "announcement" and action.get("command") == "post":
        title = (action.get("title") or "Announcement").strip()
        body = (action.get("body") or "").strip()
        if body:
            dbexec("INSERT INTO announcements(title,body,created_by) VALUES(?,?,1)", (title, body))
            log("automation", f"Posted announcement: {title}")
    elif atype == "mqtt":
        import subprocess
        topic = action.get("topic")
        payload = action.get("payload", "")
        if topic:
            subprocess.run(["mosquitto_pub", "-h", "127.0.0.1", "-t", topic, "-m", str(payload)], check=False)
            log("automation", f"MQTT publish: {topic} -> {payload}")

def conditions_ok(conds: list) -> bool:
    if not conds:
        return True
    now = datetime.now()
    for c in conds:
        ctype = c.get("type")
        if ctype == "weekday":
            allowed = c.get("value") or []
            wd0 = now.weekday()
            wd1 = wd0 + 1
            if (wd0 not in allowed) and (wd1 not in allowed):
                return False
        if ctype == "time_range":
            start = c.get("start", "00:00")
            end = c.get("end", "23:59")
            hhmm = now.strftime("%H:%M")
            if not (start <= hhmm <= end):
                return False
    return True

def run_loop(tick_seconds: int = 30):
    log("automation", "Automation engine started")
    while True:
        try:
            autos = q("SELECT * FROM automations WHERE enabled=1 ORDER BY id ASC")
            for a in autos:
                try:
                    rule = json.loads(a["rule_json"])
                except Exception:
                    continue
                trigger = rule.get("trigger") or {}
                conds = rule.get("conditions") or []
                actions = rule.get("actions") or []
                if not conditions_ok(conds):
                    continue

                if trigger.get("type") == "time":
                    at = trigger.get("at")
                    if not at:
                        continue
                    if now_hhmm() != at:
                        continue
                    recent = q(
                        "SELECT 1 FROM logs WHERE source='automation' AND message=? AND ts >= datetime('now','-59 seconds') LIMIT 1",
                        (f"FIRE:{a['id']}",),
                    )
                    if recent:
                        continue
                    dbexec("INSERT INTO logs(level,source,message) VALUES('info','automation',?)", (f"FIRE:{a['id']}",))
                    for act in actions:
                        execute_action(act)

        except Exception as e:
            log("automation", f"Engine error: {e}", level="warn")

        time.sleep(tick_seconds)
