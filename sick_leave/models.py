
from dataclasses import dataclass
from datetime import date, timedelta
from typing import Optional


class SickLeaveError(Exception):
    pass


@dataclass(frozen=True)
class Patient:
    patient_id: int
    full_name: str


@dataclass(frozen=True)
class Extension:
    start_date: date
    days: int


class SickLeave:
    def __init__(self, patient: Patient, start_date: date, days: int):
        if not 1 <= days <= 30:
            raise SickLeaveError(
                "Початкова тривалість лікарняного має бути від 1 до 30 днів."
            )

        self._patient = patient
        self._start_date = start_date
        self._initial_days = days
        self._extensions: list[Extension] = []
        self._closed_on: Optional[date] = None

    def total_days(self) -> int:
        return self._initial_days + sum(
            extension.days for extension in self._extensions
        )

    def end_date(self) -> date:
        return self._start_date + timedelta(days=self.total_days() - 1)

    def is_closed(self) -> bool:
        return self._closed_on is not None

    def extensions(self) -> tuple[Extension, ...]:
        return tuple(self._extensions)

    def extend(self, days: int) -> Extension:
        if self.is_closed():
            raise SickLeaveError(
                "Закритий лікарняний не можна продовжувати."
            )

        if not 1 <= days <= 10:
            raise SickLeaveError(
                "Одне продовження має становити від 1 до 10 днів."
            )

        if self.total_days() + days > 30:
            raise SickLeaveError(
                "Загальна тривалість лікарняного не може перевищувати 30 днів."
            )

        extension = Extension(
            start_date=self.end_date() + timedelta(days=1),
            days=days
        )

        self._extensions.append(extension)
        return extension

    def close(self, on_date: date) -> None:
        if self.is_closed():
            raise SickLeaveError("Лікарняний вже закрито.")

        if not self._start_date <= on_date <= self.end_date():
            raise SickLeaveError(
                "Дата закриття має бути в межах періоду лікарняного."
            )

        self._closed_on = on_date
