# Step 1: usage_generator.py
# Purpose: Creates a realistic sample phone usage file (screen_time_logs.csv)
# Approved libraries used: csv, datetime, random

import csv
import random
from datetime import datetime, timedelta


def generate_sample_logs(filename="screen_time_logs.csv"):
    """Generates 35 rows of realistic student phone usage logs."""
    # Tuple of fixed app records: (app_name, category)
    apps = (
        ("VS Code", "Study"),
        ("Canvas LMS", "Study"),
        ("Calculator", "Utilities"),
        ("Google Maps", "Utilities"),
        ("Instagram", "Social"),
        ("WhatsApp", "Social"),
        ("BGMI", "Gaming"),
        ("YouTube", "Social"),
    )

    rows = []
    base_day = datetime(2026, 11, 25, 10, 0, 0)

    # 1. Generate 26 normal daytime usage entries (10 AM - 8 PM)
    for i in range(26):
        app_name, category = random.choice(apps)
        log_time = base_day + timedelta(hours=(i % 10), minutes=random.randint(0, 50))
        time_str = log_time.strftime("%Y-%m-%d %H:%M:%S")
        minutes_used = random.randint(10, 45)
        opens_count = random.randint(2, 8)
        rows.append([time_str, app_name, category, minutes_used, opens_count])

    # 2. Plant Habit Alert 1: High Daily Screen Time (> 120 mins) on BGMI
    rows.append(["2026-11-26 16:30:00", "BGMI", "Gaming", 145, 6])

    # 3. Plant Habit Alert 2: Excessive Phone Pickups (> 25 opens) on WhatsApp
    rows.append(["2026-11-26 19:15:00", "WhatsApp", "Social", 55, 34])

    # 4. Plant Habit Alert 3: Late-Night Scrolling (12 AM - 4 AM) + Binge on Instagram
    rows.append(["2026-11-27 01:40:00", "Instagram", "Social", 130, 29])
    rows.append(["2026-11-27 02:20:00", "YouTube", "Social", 75, 12])

    # 5. Plant Productive Heavy Study Session (should NOT be punished as distraction)
    rows.append(["2026-11-27 14:00:00", "VS Code", "Study", 140, 5])

    random.shuffle(rows)

    with open(filename, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["timestamp", "app_name", "category", "minutes_used", "opens_count"])
        writer.writerows(rows)

    print(f"[SUCCESS] Generated {len(rows)} usage records in '{filename}'.")
