# === Stage 70: Напоминания ===
# Project: TireSwap
"""TireSwap Stage 70: expiration reminders for kits and overdue listing."""


class KitReminder:
    """Reminder attached to a kit with an expiration date."""

    def __init__(self, kit_name, expiry_date, reminder_days=0):
        self.kit_name = kit_name
        self.expiry_date = expiry_date
        self.reminder_days = reminder_days

    def is_overdue(self, today=None):
        if today is None:
            today = date.today()
        if self.reminder_days > 0:
            return today > self.expiry_date + timedelta(days=self.reminder_days)
        return today > self.expiry_date

    def __repr__(self):
        return f"KitReminder(kit_name={self.kit_name!r}, expiry_date={self.expiry_date})"


def list_overdue_reminders(reminders, today=None):
    """Return a list of reminders whose expiry date has passed."""
    if today is None:
        today = date.today()
    return [reminder for reminder in reminders if reminder.is_overdue(today)]


def add_reminder(kits, kit_name, expiry_date, reminder_days=0):
    """Append a new reminder for a kit and return the updated list."""
    reminder = KitReminder(kit_name, expiry_date, reminder_days)
    kits.append(reminder)
    return kits


if __name__ == "__main__":
    today = date(2025, 7, 1)
    reminders = []
    add_reminder(reminders, "Summer", date(2025, 6, 1), reminder_days=0)
    add_reminder(reminders, "Winter", date(2025, 8, 1), reminder_days=0)
    overdue = list_overdue_reminders(reminders, today)
    print("Overdue reminders:")
    for reminder in overdue:
        print(" -", reminder)
