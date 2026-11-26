import calendar

from datetime import date

from backend.database.db import get_connection

from backend.models.birthday import Birthday


# VALIDATE BIRTHDAY INFORMATION

def validate_birthday(name, month, day):

    if not name or not name.strip():

        raise ValueError("Name is required.")

    try:

        month = int(month)

        day = int(day)

    except (TypeError, ValueError):

        raise ValueError(
            "Birth month and date must be numbers."
        )

    if not 1 <= month <= 12:

        raise ValueError(
            "Birth month must be between 1 and 12."
        )

    maximum_day = calendar.monthrange(2000, month)[1]

    if not 1 <= day <= maximum_day:

        raise ValueError(
            f"That month must have a day between 1 and {maximum_day}."
        )

    return name.strip(), month, day


# CREATE BIRTHDAY

def create_birthday(
    name,
    month,
    day,
    photo_path=None,
    message=""
):

    name, month, day = validate_birthday(
        name,
        month,
        day
    )

    with get_connection() as connection:

        cursor = connection.execute("""

            INSERT INTO birthdays (

                name,
                birth_month,
                birth_date,
                photo_path,
                birthday_message

            )

            VALUES (?, ?, ?, ?, ?)

        """, (
            name,
            month,
            day,
            photo_path,
            message.strip() or None
        ))

        row = connection.execute(

            "SELECT * FROM birthdays WHERE id = ?",

            (cursor.lastrowid,)

        ).fetchone()

    return Birthday.from_row(row).to_dict()


# RETRIEVE ALL BIRTHDAYS

def get_all_birthdays():

    with get_connection() as connection:

        rows = connection.execute("""

            SELECT * FROM birthdays

            ORDER BY birth_month, birth_date, name COLLATE NOCASE

        """).fetchall()

    return [

        Birthday.from_row(row).to_dict()

        for row in rows

    ]


# RETRIEVE ONE BIRTHDAY

def get_birthday(birthday_id):

    with get_connection() as connection:

        row = connection.execute(

            "SELECT * FROM birthdays WHERE id = ?",

            (birthday_id,)

        ).fetchone()

    return Birthday.from_row(row).to_dict() if row else None


# UPDATE BIRTHDAY

def update_birthday(
    birthday_id,
    name,
    month,
    day,
    photo_path=None,
    message="",
    keep_existing_photo=True
):

    name, month, day = validate_birthday(
        name,
        month,
        day
    )

    with get_connection() as connection:

        existing = connection.execute(

            "SELECT * FROM birthdays WHERE id = ?",

            (birthday_id,)

        ).fetchone()

        if not existing:

            return None

        if photo_path:

            final_photo = photo_path

        elif keep_existing_photo:

            final_photo = existing["photo_path"]

        else:

            final_photo = None

        connection.execute("""

            UPDATE birthdays

            SET

                name = ?,

                birth_month = ?,

                birth_date = ?,

                photo_path = ?,

                birthday_message = ?,

                updated_at = CURRENT_TIMESTAMP

            WHERE id = ?

        """, (

            name,
            month,
            day,
            final_photo,
            message.strip() or None,
            birthday_id

        ))

        row = connection.execute(

            "SELECT * FROM birthdays WHERE id = ?",

            (birthday_id,)

        ).fetchone()

    return Birthday.from_row(row).to_dict()


# DELETE BIRTHDAY

def delete_birthday(birthday_id):

    with get_connection() as connection:

        row = connection.execute(

            "SELECT * FROM birthdays WHERE id = ?",

            (birthday_id,)

        ).fetchone()

        if not row:

            return None

        connection.execute(

            "DELETE FROM birthdays WHERE id = ?",

            (birthday_id,)

        )

    return dict(row)


# CALCULATE NEXT BIRTHDAY

def next_birthday(month, day, today=None):

    today = today or date.today()

    year = today.year

    while True:

        try:

            candidate = date(year, month, day)

        except ValueError:

            # February 29 in a non-leap year.

            candidate = date(year, 2, 28)

        if candidate >= today:

            return candidate

        year += 1


# ADD UPCOMING BIRTHDAY INFORMATION

def add_next_birthday(record, today=None):

    upcoming = next_birthday(

        record["birth_month"],

        record["birth_date"],

        today

    )

    record = dict(record)

    record["next_birthday"] = upcoming.isoformat()

    record["days_until"] = (

        upcoming - (today or date.today())

    ).days

    return record