import json
import hashlib
from datetime import datetime, timedelta, timezone

# events.json を読み込む
with open("events.json", "r", encoding="utf-8") as f:
    events = json.load(f)

now = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")

ics_lines = [
    "BEGIN:VCALENDAR",
    "VERSION:2.0",
    "PRODID:-//economy-calendar//JP",
    "CALSCALE:GREGORIAN",
    "X-WR-CALNAME:経済カレンダー",
    "X-WR-TIMEZONE:Asia/Tokyo",
]

for event in events:
    # JST(日本時間)の日付・時刻を組み立てる
    date_str = event["date"]  # "2026-08-07"
    time_str = event["time_jst"]  # "21:30"
    dt_jst = datetime.strptime(date_str + " " + time_str, "%Y-%m-%d %H:%M")

    # JST -> UTC への変換(9時間引く)
    dt_utc_start = dt_jst - timedelta(hours=9)
    dt_utc_end = dt_utc_start + timedelta(minutes=event.get("duration_minutes", 30))

    dtstart = dt_utc_start.strftime("%Y%m%dT%H%M%SZ")
    dtend = dt_utc_end.strftime("%Y%m%dT%H%M%SZ")

    # UIDはイベント名+日付から固定生成する
    # -> 内容を編集して再生成しても「同じ予定の更新」として扱われ、重複登録されない
    uid_seed = event["name"] + event["date"]
    uid = hashlib.md5(uid_seed.encode("utf-8")).hexdigest() + "@economy-calendar"

    ics_lines.append("BEGIN:VEVENT")
    ics_lines.append("UID:" + uid)
    ics_lines.append("DTSTAMP:" + now)
    ics_lines.append("SUMMARY:" + event["name"])
    ics_lines.append("DTSTART:" + dtstart)
    ics_lines.append("DTEND:" + dtend)
    ics_lines.append("DESCRIPTION:" + event["desc"])
    ics_lines.append("END:VEVENT")

ics_lines.append("END:VCALENDAR")

ics_text = "\r\n".join(ics_lines) + "\r\n"

with open("calendar.ics", "w", encoding="utf-8", newline="") as f:
    f.write(ics_text)

print("calendar.ics を生成しました。イベント数:", len(events))
