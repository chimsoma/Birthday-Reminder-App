from datetime import date

import pytest

from backend.services.birthday_service import (
    next_birthday,
    validate_birthday
)


def test_valid_birthday():

    assert validate_birthday(
        "Ada",
        2,
        29
    ) == ("Ada", 2, 29)


def test_rejects_invalid_date():

    with pytest.raises(ValueError):

        validate_birthday(
            "Ada",
            2,
            30
        )


def test_next_birthday_later_this_year():

    assert next_birthday(

        12,
        4,
        date(2026, 11, 26)

    ) == date(2026, 12, 4)


def test_next_birthday_moves_to_next_year():

    assert next_birthday(

        2,
        10,
        date(2026, 11, 26)

    ) == date(2027, 2, 10)


def test_february_29_non_leap_year():

    assert next_birthday(

        2,
        29,
        date(2027, 1, 1)

    ) == date(2027, 2, 28)