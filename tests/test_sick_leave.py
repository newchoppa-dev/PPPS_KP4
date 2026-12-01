
from datetime import date

import pytest

from sick_leave import Patient, SickLeave, SickLeaveError


@pytest.fixture
def sick_leave():
    patient = Patient(1, "Петренко Олександр")
    return SickLeave(patient, date(2026, 12, 1), 15)


def test_open_sick_leave(sick_leave):
    assert sick_leave.total_days() == 15
    assert sick_leave.end_date() == date(2026, 12, 15)
    assert not sick_leave.is_closed()
    assert sick_leave.extensions() == ()


def test_extend_sick_leave(sick_leave):
    extension = sick_leave.extend(5)

    assert extension.start_date == date(2026, 12, 16)
    assert extension.days == 5
    assert sick_leave.total_days() == 20
    assert sick_leave.end_date() == date(2026, 12, 20)
    assert sick_leave.extensions() == (extension,)


def test_close_sick_leave(sick_leave):
    sick_leave.close(date(2026, 12, 15))

    assert sick_leave.is_closed()


def test_extension_exactly_10_days(sick_leave):
    extension = sick_leave.extend(10)

    assert extension.days == 10
    assert sick_leave.total_days() == 25


def test_extension_over_10_days(sick_leave):
    with pytest.raises(SickLeaveError):
        sick_leave.extend(11)


def test_total_exactly_30_days(sick_leave):
    sick_leave.extend(10)
    sick_leave.extend(5)

    assert sick_leave.total_days() == 30
    assert sick_leave.end_date() == date(2026, 12, 30)


def test_total_over_30_days(sick_leave):
    sick_leave.extend(10)

    with pytest.raises(SickLeaveError):
        sick_leave.extend(6)


def test_extend_closed_sick_leave(sick_leave):
    sick_leave.close(date(2026, 12, 15))

    with pytest.raises(SickLeaveError):
        sick_leave.extend(1)


def test_state_unchanged_after_rejected_extension(sick_leave):
    sick_leave.extend(10)

    previous_days = sick_leave.total_days()
    previous_end_date = sick_leave.end_date()
    previous_extensions = sick_leave.extensions()

    with pytest.raises(SickLeaveError):
        sick_leave.extend(6)

    assert sick_leave.total_days() == previous_days
    assert sick_leave.end_date() == previous_end_date
    assert sick_leave.extensions() == previous_extensions


def test_invalid_initial_duration():
    patient = Patient(1, "Петренко Олександр")

    with pytest.raises(SickLeaveError):
        SickLeave(patient, date(2026, 12, 1), 31)


def test_close_outside_period(sick_leave):
    with pytest.raises(SickLeaveError):
        sick_leave.close(date(2026, 12, 16))

    assert not sick_leave.is_closed()


def test_close_twice(sick_leave):
    sick_leave.close(date(2026, 12, 15))

    with pytest.raises(SickLeaveError):
        sick_leave.close(date(2026, 12, 15))
