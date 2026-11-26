from dataclasses import dataclass


@dataclass
class Birthday:

    id: int

    name: str

    birth_month: int

    birth_date: int

    photo_path: str | None

    birthday_message: str | None

    created_at: str

    updated_at: str


    @classmethod
    def from_row(cls, row):

        return cls(**dict(row))


    def to_dict(self):

        return {

            "id": self.id,

            "name": self.name,

            "birth_month": self.birth_month,

            "birth_date": self.birth_date,

            "photo_path": self.photo_path,

            "birthday_message": self.birthday_message,

            "created_at": self.created_at,

            "updated_at": self.updated_at

        }