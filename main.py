
from datetime import date

from sick_leave import Patient, SickLeave, SickLeaveError


def main():
    patient = Patient(1, "Петренко Олександр")

    print("1. Відкриття лікарняного")

    sick_leave = SickLeave(patient, date(2026, 12, 1), 15)

    print(f"Пацієнт: {patient.full_name}")
    print(f"Тривалість: {sick_leave.total_days()} днів")
    print(f"Дата завершення: {sick_leave.end_date()}")
    print()

    print("2. Продовження лікарняного")

    extension = sick_leave.extend(10)

    print(f"Початок продовження: {extension.start_date}")
    print(f"Тривалість продовження: {extension.days} днів")
    print(f"Загальна тривалість: {sick_leave.total_days()} днів")
    print(f"Нова дата завершення: {sick_leave.end_date()}")

    print("\nСпроба порушення правила:")

    try:
        sick_leave.extend(6)
    except SickLeaveError as error:
        print(f"Відмовлено: {error}")

    print(f"Поточна тривалість: {sick_leave.total_days()} днів")
    print()

    print("3. Закриття лікарняного")

    closing_date = date(2026, 12, 25)
    sick_leave.close(closing_date)

    print(f"Дата закриття: {closing_date}")
    print(f"Лікарняний закрито: {'так' if sick_leave.is_closed() else 'ні'}")


if __name__ == "__main__":
    main()
