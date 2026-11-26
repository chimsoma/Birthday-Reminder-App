from pathlib import Path

from uuid import uuid4

from flask import (
    Blueprint,
    current_app,
    jsonify,
    request,
    send_from_directory
)

from werkzeug.utils import secure_filename

from backend.services.birthday_service import (
    add_next_birthday,
    create_birthday,
    delete_birthday,
    get_all_birthdays,
    get_birthday,
    update_birthday
)


birthday_bp = Blueprint("birthdays", __name__)


ALLOWED_EXTENSIONS = {
    "jpg",
    "jpeg",
    "png",
    "webp",
    "gif"
}


# SAVE PHOTOGRAPH

def save_photo(file):

    if not file or not file.filename:

        return None

    safe_name = secure_filename(file.filename)

    if "." not in safe_name:

        raise ValueError(
            "Photo must be a JPG, PNG, WEBP or GIF image."
        )

    extension = safe_name.rsplit(".", 1)[1].lower()

    if extension not in ALLOWED_EXTENSIONS:

        raise ValueError(
            "Photo must be a JPG, PNG, WEBP or GIF image."
        )

    filename = f"{uuid4().hex}.{extension}"

    file.save(

        Path(current_app.config["UPLOAD_FOLDER"]) / filename

    )

    return filename


# GET ALL BIRTHDAYS

@birthday_bp.get("")
def list_birthdays():

    records = [

        add_next_birthday(item)

        for item in get_all_birthdays()

    ]

    records.sort(

        key=lambda item: (

            item["next_birthday"],

            item["name"].lower()

        )

    )

    return jsonify(records)


# ADD BIRTHDAY

@birthday_bp.post("")
def add_birthday():

    try:

        photo_path = save_photo(
            request.files.get("photo")
        )

        record = create_birthday(

            request.form.get("name", ""),

            request.form.get("birth_month", ""),

            request.form.get("birth_date", ""),

            photo_path,

            request.form.get("birthday_message", "")

        )

        return jsonify(add_next_birthday(record)), 201

    except ValueError as error:

        return jsonify({"error": str(error)}), 400


# GET ONE BIRTHDAY

@birthday_bp.get("/<int:birthday_id>")
def birthday_details(birthday_id):

    record = get_birthday(birthday_id)

    if not record:

        return jsonify({
            "error": "Birthday record not found."
        }), 404

    return jsonify(add_next_birthday(record))


# EDIT BIRTHDAY

@birthday_bp.put("/<int:birthday_id>")
def edit_birthday(birthday_id):

    try:

        new_photo = save_photo(
            request.files.get("photo")
        )

        remove_photo = (
            request.form.get("remove_photo") == "true"
        )

        record = update_birthday(

            birthday_id,

            request.form.get("name", ""),

            request.form.get("birth_month", ""),

            request.form.get("birth_date", ""),

            new_photo,

            request.form.get("birthday_message", ""),

            keep_existing_photo=not remove_photo

        )

        if not record:

            return jsonify({
                "error": "Birthday record not found."
            }), 404

        return jsonify(add_next_birthday(record))

    except ValueError as error:

        return jsonify({"error": str(error)}), 400


# DELETE BIRTHDAY

@birthday_bp.delete("/<int:birthday_id>")
def remove_birthday(birthday_id):

    record = delete_birthday(birthday_id)

    if not record:

        return jsonify({
            "error": "Birthday record not found."
        }), 404

    if record.get("photo_path"):

        photo = (

            Path(current_app.config["UPLOAD_FOLDER"])

            / record["photo_path"]

        )

        if photo.exists():

            photo.unlink()

    return jsonify({
        "message": "Birthday deleted successfully."
    })


# DISPLAY UPLOADED PHOTOGRAPH

@birthday_bp.get("/photos/<path:filename>")
def birthday_photo(filename):

    return send_from_directory(

        current_app.config["UPLOAD_FOLDER"],

        filename

    )