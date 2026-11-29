# Step 2: models.py
# Purpose: Defines OOP classes (Encapsulation, Inheritance, Method Overriding) & CSV Parser
# Approved libraries used: csv, datetime

import csv
from datetime import datetime

# Tuples for immutable rules and categories
LATE_NIGHT_HOURS = (0, 1, 2, 3, 4)
PRODUCTIVE_CATEGORIES = ("Study", "Utilities")


class AppUsage:
    """Base class representing a single app usage entry (EL Activity 6)."""

    def __init__(self, timestamp, app_name, category, minutes_used, opens_count):
        # Protected attributes (single underscore) for encapsulation
        self._timestamp = timestamp
        self._app_name = app_name
        self._category = category
        self._minutes_used = minutes_used
        self._opens_count = opens_count

    # Getter methods to safely read protected data
    def get_app_name(self):
        return self._app_name

    def get_category(self):
        return self._category

    def get_minutes(self):
        return self._minutes_used

    def get_opens(self):
        return self._opens_count

    def is_late_night(self):
        """Returns True if usage occurred between 12 AM and 4 AM."""
        dt = datetime.strptime(self._timestamp, "%Y-%m-%d %H:%M:%S")
        return dt.hour in LATE_NIGHT_HOURS

    def get_summary(self):
        """Base method overridden by child classes."""
        return f"[{self._timestamp}] {self._app_name}: {self._minutes_used} mins"


class ProductiveApp(AppUsage):
    """Child class for Study & Utility apps (Inheritance & Overriding)."""

    def __init__(self, timestamp, app_name, category, minutes_used, opens_count):
        super().__init__(timestamp, app_name, category, minutes_used, opens_count)
        self.focus_tag = "Academic / Essential"

    def get_summary(self):
        return (f"[PRODUCTIVE] {self._app_name} ({self._category}): "
                f"{self._minutes_used} mins | {self._opens_count} opens")


class EntertainmentApp(AppUsage):
    """Child class for Social & Gaming apps (Inheritance & Overriding)."""

    def __init__(self, timestamp, app_name, category, minutes_used, opens_count):
        super().__init__(timestamp, app_name, category, minutes_used, opens_count)
        self.distraction_tag = "Leisure / High-Dopamine"

    def get_summary(self):
        return (f"[ENTERTAINMENT] {self._app_name} ({self._category}): "
                f"{self._minutes_used} mins | {self._opens_count} opens")


def load_usage_logs(filename="screen_time_logs.csv"):
    """Parses CSV rows into ProductiveApp or EntertainmentApp objects safely."""
    records = []  # List of AppUsage objects
    skipped = 0

    with open(filename, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                ts = row["timestamp"].strip()
                app = row["app_name"].strip()
                cat = row["category"].strip()
                mins = int(row["minutes_used"])
                opens = int(row["opens_count"])

                # Validate date format and non-negative numbers
                datetime.strptime(ts, "%Y-%m-%d %H:%M:%S")
                if mins < 0 or opens < 0:
                    raise ValueError("Negative usage values are invalid")

                if cat in PRODUCTIVE_CATEGORIES:
                    records.append(ProductiveApp(ts, app, cat, mins, opens))
                else:
                    records.append(EntertainmentApp(ts, app, cat, mins, opens))

            except (ValueError, KeyError, TypeError):
                # Skip corrupted rows without crashing
                skipped += 1

    if skipped > 0:
        print(f"[WARNING] Safely skipped {skipped} corrupted CSV row(s).")
    return records
    
    def summarize_records(records):
    """Returns total count of productive vs entertainment log objects."""
    productive_count = sum(1 for r in records if isinstance(r, ProductiveApp))
    entertainment_count = len(records) - productive_count
    return {
        "total": len(records),
        "productive": productive_count,
        "entertainment": entertainment_count,
    }
