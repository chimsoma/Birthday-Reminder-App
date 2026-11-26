from flask import Blueprint, Response
from datetime import datetime, timezone
from backend.services.birthday_service import get_all_birthdays

calendar_bp = Blueprint("calendar", __name__)


def escape_ics(value):
    return (
        str(value)
        .replace("\\", "\\\\")
        .replace(";", "\\;")
        .replace(",", "\\,")
        .replace("\n", "\\n")
    )


@calendar_bp.route("/export", methods=["GET"])
def export_calendar():
    birthdays = get_all_birthdays()

    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//Birthday Reminder//EN",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
    ]

    for birthday in birthdays:
        lines.extend([
            "BEGIN:VEVENT",
            f"UID:birthday-{birthday['id']}@birthday-reminder.local",
            f"DTSTAMP:{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')}",
            f"DTSTART;VALUE=DATE:2000{birthday['birth_month']:02d}{birthday['birth_date']:02d}",
            "RRULE:FREQ=YEARLY",
            f"SUMMARY:{escape_ics(birthday['name'])}'s Birthday",
            f"DESCRIPTION:{escape_ics(birthday.get('birthday_message') or 'Birthday reminder')}",
            "BEGIN:VALARM",
            "TRIGGER:-P1D",
            "ACTION:DISPLAY",
            f"DESCRIPTION:Tomorrow is {escape_ics(birthday['name'])}'s birthday",
            "END:VALARM",
            "END:VEVENT",
        ])

    lines.append("END:VCALENDAR")

    calendar_content = "\r\n".join(lines) + "\r\n"

    return Response(
        calendar_content,
        mimetype="text/calendar",
        headers={
            "Content-Disposition": "attachment; filename=birthdays.ics"
        },
    )
