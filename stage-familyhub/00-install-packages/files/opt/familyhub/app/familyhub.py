import os
import json
import subprocess
from datetime import datetime, timedelta
from flask import Flask, render_template, request, redirect, url_for, jsonify

from db import q, one, exec as dbexec, setting_get, setting_set, log
from services.weather import get_weather_brief
from services.rss import get_rss_items

APP_TITLE = "FamilyHub OS"
ADMIN_USER_ID = 1

app = Flask(__name__)

def ui_orientation() -> str:
    ori = setting_get("ui_orientation", "landscape")
    return ori if ori in ("portrait", "landscape") else "landscape"

def rotate_enabled() -> bool:
    return setting_get("rotate_display_on_toggle", "1") == "1"

def maybe_rotate_display_for_orientation(ori: str) -> None:
    if not rotate_enabled():
        return
    rot = "left" if ori == "portrait" else "normal"
    setting_set("display_rotation", rot)
    try:
        subprocess.run(["/usr/local/bin/familyhub-rotate.sh", rot], check=False)
    except Exception:
        pass

@app.context_processor
def inject_globals():
    return {
        "APP_TITLE": APP_TITLE,
        "ui_orientation": ui_orientation(),
    }

@app.get("/")
def home():
    today = datetime.now().strftime("%Y-%m-%d")
    now = datetime.now().strftime("%Y-%m-%d %H:%M")

    events = q(
        "SELECT e.*, c.name AS cal_name, c.color AS cal_color "
        "FROM events e LEFT JOIN calendars c ON c.id=e.calendar_id "
        "WHERE substr(e.start_ts,1,10)=? "
        "ORDER BY e.start_ts ASC LIMIT 20",
        (today,),
    )

    tasks = q("SELECT * FROM tasks WHERE status='open' ORDER BY due_ts IS NULL, due_ts ASC, created_at DESC LIMIT 10")
    chores = q("SELECT * FROM chores ORDER BY next_due_ts IS NULL, next_due_ts ASC, created_at DESC LIMIT 10")

    weather = get_weather_brief()
    rss = get_rss_items()

    ann = q("SELECT * FROM announcements ORDER BY created_at DESC LIMIT 3")

    return render_template(
        "home.html",
        now=now,
        events=events,
        tasks=tasks,
        chores=chores,
        weather=weather,
        rss=rss,
        announcements=ann
    )

@app.get("/calendar")
def calendar_page():
    calendars = q("SELECT * FROM calendars ORDER BY id ASC")
    start = datetime.now().date()
    end = start + timedelta(days=7)
    events = q(
        "SELECT e.*, c.name AS cal_name, c.color AS cal_color "
        "FROM events e LEFT JOIN calendars c ON c.id=e.calendar_id "
        "WHERE date(substr(e.start_ts,1,10)) >= date(?) AND date(substr(e.start_ts,1,10)) < date(?) "
        "ORDER BY e.start_ts ASC",
        (start.isoformat(), end.isoformat()),
    )
    return render_template("calendar.html", calendars=calendars, events=events, start=start, end=end)

@app.post("/calendar/add")
def calendar_add_event():
    calendar_id = int(request.form.get("calendar_id", "1"))
    title = (request.form.get("title") or "").strip()
    start_ts = (request.form.get("start_ts") or "").strip()
    end_ts = (request.form.get("end_ts") or "").strip() or None
    location = (request.form.get("location") or "").strip() or None
    notes = (request.form.get("notes") or "").strip() or None
    if not title or not start_ts:
        return redirect(url_for("calendar_page"))
    dbexec(
        "INSERT INTO events(calendar_id,title,start_ts,end_ts,location,notes,created_by) VALUES(?,?,?,?,?,?,?)",
        (calendar_id, title, start_ts, end_ts, location, notes, ADMIN_USER_ID),
    )
    return redirect(url_for("calendar_page"))

@app.post("/calendar/delete/<int:event_id>")
def calendar_delete_event(event_id: int):
    dbexec("DELETE FROM events WHERE id=?", (event_id,))
    return redirect(url_for("calendar_page"))

@app.get("/tasks")
def tasks_page():
    tasks = q("SELECT * FROM tasks ORDER BY status='done', due_ts IS NULL, due_ts ASC, created_at DESC")
    return render_template("tasks.html", tasks=tasks)

@app.post("/tasks/add")
def tasks_add():
    title = (request.form.get("title") or "").strip()
    due_ts = (request.form.get("due_ts") or "").strip() or None
    priority = int(request.form.get("priority", "2"))
    if not title:
        return redirect(url_for("tasks_page"))
    dbexec(
        "INSERT INTO tasks(title,due_ts,priority,created_by) VALUES(?,?,?,?)",
        (title, due_ts, priority, ADMIN_USER_ID),
    )
    return redirect(url_for("tasks_page"))

@app.post("/tasks/done/<int:task_id>")
def tasks_done(task_id: int):
    dbexec("UPDATE tasks SET status='done' WHERE id=?", (task_id,))
    return redirect(url_for("tasks_page"))

@app.post("/tasks/open/<int:task_id>")
def tasks_open(task_id: int):
    dbexec("UPDATE tasks SET status='open' WHERE id=?", (task_id,))
    return redirect(url_for("tasks_page"))

@app.post("/tasks/delete/<int:task_id>")
def tasks_delete(task_id: int):
    dbexec("DELETE FROM tasks WHERE id=?", (task_id,))
    return redirect(url_for("tasks_page"))

@app.get("/chores")
def chores_page():
    chores = q("SELECT * FROM chores ORDER BY next_due_ts IS NULL, next_due_ts ASC, created_at DESC")
    return render_template("chores.html", chores=chores)

@app.post("/chores/add")
def chores_add():
    title = (request.form.get("title") or "").strip()
    cadence = (request.form.get("cadence") or "weekly").strip()
    points = int(request.form.get("points") or "1")
    if cadence not in ("daily", "weekly", "monthly"):
        cadence = "weekly"
    if not title:
        return redirect(url_for("chores_page"))
    dbexec(
        "INSERT INTO chores(title,cadence,points,next_due_ts) VALUES(?,?,?,datetime('now'))",
        (title, cadence, points),
    )
    return redirect(url_for("chores_page"))

@app.post("/chores/done/<int:chore_id>")
def chores_done(chore_id: int):
    row = one("SELECT cadence FROM chores WHERE id=?", (chore_id,))
    cadence = row["cadence"] if row else "weekly"
    if cadence == "daily":
        bump = "+1 day"
    elif cadence == "monthly":
        bump = "+30 day"
    else:
        bump = "+7 day"
    dbexec(
        "UPDATE chores SET last_done_ts=datetime('now'), next_due_ts=datetime('now', ?) WHERE id=?",
        (bump, chore_id),
    )
    return redirect(url_for("chores_page"))

@app.post("/chores/delete/<int:chore_id>")
def chores_delete(chore_id: int):
    dbexec("DELETE FROM chores WHERE id=?", (chore_id,))
    return redirect(url_for("chores_page"))

@app.get("/lists")
def lists_page():
    lists = q("SELECT * FROM lists ORDER BY id ASC")
    selected_id = int(request.args.get("id") or (lists[0]["id"] if lists else 1))
    items = q("SELECT * FROM list_items WHERE list_id=? ORDER BY checked ASC, created_at DESC", (selected_id,))
    return render_template("lists.html", lists=lists, selected_id=selected_id, items=items)

@app.post("/lists/add")
def lists_add():
    name = (request.form.get("name") or "").strip()
    ltype = (request.form.get("type") or "custom").strip()
    if not name:
        return redirect(url_for("lists_page"))
    dbexec("INSERT INTO lists(name,type) VALUES(?,?)", (name, ltype))
    return redirect(url_for("lists_page"))

@app.post("/lists/<int:list_id>/item")
def lists_add_item(list_id: int):
    text = (request.form.get("text") or "").strip()
    if text:
        dbexec("INSERT INTO list_items(list_id,text) VALUES(?,?)", (list_id, text))
    return redirect(url_for("lists_page", id=list_id))

@app.post("/list-items/toggle/<int:item_id>")
def list_item_toggle(item_id: int):
    dbexec("UPDATE list_items SET checked=CASE WHEN checked=1 THEN 0 ELSE 1 END WHERE id=?", (item_id,))
    row = one("SELECT list_id FROM list_items WHERE id=?", (item_id,))
    return redirect(url_for("lists_page", id=(row["list_id"] if row else 1)))

@app.post("/list-items/delete/<int:item_id>")
def list_item_delete(item_id: int):
    row = one("SELECT list_id FROM list_items WHERE id=?", (item_id,))
    dbexec("DELETE FROM list_items WHERE id=?", (item_id,))
    return redirect(url_for("lists_page", id=(row["list_id"] if row else 1)))

@app.get("/notes")
def notes_page():
    notes = q("SELECT * FROM notes ORDER BY pinned DESC, created_at DESC")
    return render_template("notes.html", notes=notes)

@app.post("/notes/add")
def notes_add():
    title = (request.form.get("title") or "").strip() or None
    body = (request.form.get("body") or "").strip()
    pinned = 1 if request.form.get("pinned") == "1" else 0
    if body:
        dbexec("INSERT INTO notes(title,body,pinned,created_by) VALUES(?,?,?,?)", (title, body, pinned, ADMIN_USER_ID))
    return redirect(url_for("notes_page"))

@app.post("/notes/pin/<int:note_id>")
def notes_pin(note_id: int):
    dbexec("UPDATE notes SET pinned=CASE WHEN pinned=1 THEN 0 ELSE 1 END WHERE id=?", (note_id,))
    return redirect(url_for("notes_page"))

@app.post("/notes/delete/<int:note_id>")
def notes_delete(note_id: int):
    dbexec("DELETE FROM notes WHERE id=?", (note_id,))
    return redirect(url_for("notes_page"))

@app.get("/meals")
def meals_page():
    today = datetime.now().strftime("%Y-%m-%d")
    date = request.args.get("date") or today
    meals = q("SELECT * FROM meals WHERE date=? ORDER BY meal_type ASC", (date,))
    return render_template("meals.html", meals=meals, date=date)

@app.post("/meals/add")
def meals_add():
    date = (request.form.get("date") or "").strip()
    meal_type = (request.form.get("meal_type") or "dinner").strip()
    title = (request.form.get("title") or "").strip()
    notes = (request.form.get("notes") or "").strip() or None
    if date and title and meal_type in ("breakfast", "lunch", "dinner"):
        dbexec("INSERT INTO meals(date,meal_type,title,notes) VALUES(?,?,?,?)", (date, meal_type, title, notes))
    return redirect(url_for("meals_page", date=date))

@app.post("/meals/delete/<int:meal_id>")
def meals_delete(meal_id: int):
    row = one("SELECT date FROM meals WHERE id=?", (meal_id,))
    dbexec("DELETE FROM meals WHERE id=?", (meal_id,))
    return redirect(url_for("meals_page", date=(row["date"] if row else datetime.now().strftime("%Y-%m-%d"))))

@app.get("/devices")
def devices_page():
    devices = q("SELECT * FROM devices ORDER BY id ASC")
    return render_template("devices.html", devices=devices)

@app.post("/devices/add")
def devices_add():
    name = (request.form.get("name") or "").strip()
    kind = (request.form.get("kind") or "custom").strip()
    topic_state = (request.form.get("topic_state") or "").strip() or None
    topic_set = (request.form.get("topic_set") or "").strip() or None
    if name and topic_set:
        dbexec(
            "INSERT INTO devices(name,kind,protocol,topic_state,topic_set) VALUES(?,?,?,?,?)",
            (name, kind, "mqtt", topic_state, topic_set),
        )
    return redirect(url_for("devices_page"))

@app.post("/devices/set/<int:device_id>")
def devices_set(device_id: int):
    value = (request.form.get("value") or "").strip()
    row = one("SELECT topic_set FROM devices WHERE id=?", (device_id,))
    if row and row["topic_set"]:
        topic = row["topic_set"]
        try:
            subprocess.run(["mosquitto_pub", "-h", "127.0.0.1", "-t", topic, "-m", value], check=False)
            log("ui", f"MQTT set: {topic} -> {value}")
        except Exception:
            log("ui", f"Failed MQTT set: {topic} -> {value}", level="warn")
    return redirect(url_for("devices_page"))

@app.post("/devices/delete/<int:device_id>")
def devices_delete(device_id: int):
    dbexec("DELETE FROM devices WHERE id=?", (device_id,))
    return redirect(url_for("devices_page"))

@app.get("/automations")
def automations_page():
    autos = q("SELECT * FROM automations ORDER BY created_at DESC")
    return render_template("automations.html", automations=autos)

@app.post("/automations/add")
def automations_add():
    name = (request.form.get("name") or "").strip()
    rule_json = (request.form.get("rule_json") or "").strip()
    enabled = 1 if request.form.get("enabled") == "1" else 0
    if not name or not rule_json:
        return redirect(url_for("automations_page"))
    try:
        _ = json.loads(rule_json)
    except Exception:
        return redirect(url_for("automations_page"))
    dbexec("INSERT INTO automations(name,enabled,rule_json) VALUES(?,?,?)", (name, enabled, rule_json))
    return redirect(url_for("automations_page"))

@app.post("/automations/toggle/<int:auto_id>")
def automations_toggle(auto_id: int):
    dbexec("UPDATE automations SET enabled=CASE WHEN enabled=1 THEN 0 ELSE 1 END WHERE id=?", (auto_id,))
    return redirect(url_for("automations_page"))

@app.post("/automations/delete/<int:auto_id>")
def automations_delete(auto_id: int):
    dbexec("DELETE FROM automations WHERE id=?", (auto_id,))
    return redirect(url_for("automations_page"))

@app.get("/settings")
def settings_page():
    s = {
        "ui_orientation": ui_orientation(),
        "display_rotation": setting_get("display_rotation", "normal"),
        "rotate_display_on_toggle": setting_get("rotate_display_on_toggle", "1"),
    }
    return render_template("settings.html", s=s)

@app.post("/settings/orientation")
def settings_orientation_post():
    ori = (request.form.get("ui_orientation") or "").strip()
    if ori not in ("portrait", "landscape"):
        return redirect(url_for("settings_page"))
    setting_set("ui_orientation", ori)
    maybe_rotate_display_for_orientation(ori)
    return redirect(url_for("settings_page"))

@app.post("/settings/toggle_orientation")
def settings_toggle_orientation():
    next_ori = "portrait" if ui_orientation() == "landscape" else "landscape"
    setting_set("ui_orientation", next_ori)
    maybe_rotate_display_for_orientation(next_ori)
    return jsonify({"ok": True, "ui_orientation": next_ori})

@app.post("/settings/rotate_enabled")
def settings_rotate_enabled_post():
    enabled = "1" if request.form.get("rotate_display_on_toggle") == "1" else "0"
    setting_set("rotate_display_on_toggle", enabled)
    return redirect(url_for("settings_page"))

@app.get("/api/v1/settings")
def api_settings():
    return jsonify({
        "ui_orientation": ui_orientation(),
        "display_rotation": setting_get("display_rotation", "normal"),
        "rotate_display_on_toggle": rotate_enabled(),
    })

@app.post("/api/v1/settings/orientation")
def api_settings_orientation():
    data = request.get_json(force=True)
    ori = (data.get("ui_orientation") or "").strip()
    rotate_display = bool(data.get("rotate_display", True))
    if ori not in ("portrait", "landscape"):
        return jsonify({"error": "ui_orientation must be portrait or landscape"}), 400
    setting_set("ui_orientation", ori)
    if rotate_display:
        maybe_rotate_display_for_orientation(ori)
    return jsonify({"ok": True, "ui_orientation": ori})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
