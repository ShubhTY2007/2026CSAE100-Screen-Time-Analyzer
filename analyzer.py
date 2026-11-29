# Step 3: analyzer.py
# Purpose: Evaluates 3 habit rules, computes Distraction Scores, exports CSV & Chart
# Approved libraries used: csv, matplotlib

import csv
import matplotlib.pyplot as plt
from models import EntertainmentApp


def analyze_screen_time(records):
    """Analyzes AppUsage objects and calculates Distraction Scores per app."""
    app_stats = {}  # Dictionary: {app_name: {"category", "minutes", "opens", "score", "alerts"}}
    category_minutes = {"Study": 0, "Social": 0, "Gaming": 0, "Utilities": 0}
    flagged_apps = set()  # Set of unique apps that triggered at least one alert

    for log in records:
        app = log.get_app_name()
        cat = log.get_category()
        mins = log.get_minutes()
        opens = log.get_opens()

        # Accumulate category totals for bar chart
        category_minutes[cat] = category_minutes.get(cat, 0) + mins

        if app not in app_stats:
            app_stats[app] = {
                "category": cat,
                "minutes": 0,
                "opens": 0,
                "score": 0,
                "alerts": set()
            }

        app_stats[app]["minutes"] += mins
        app_stats[app]["opens"] += opens

        # Apply distraction penalty rules primarily to EntertainmentApp objects
        if isinstance(log, EntertainmentApp):
            # Rule 1: High Daily Screen Time (> 120 mins)
            if mins > 120:
                app_stats[app]["score"] += 40
                app_stats[app]["alerts"].add("Binge Usage (>120m)")
                flagged_apps.add(app)

            # Rule 2: Excessive Phone Pickups (> 25 opens)
            if opens > 25:
                app_stats[app]["score"] += 30
                app_stats[app]["alerts"].add("Excessive Opens (>25)")
                flagged_apps.add(app)

            # Rule 3: Late-Night Scrolling (12 AM - 4 AM)
            if log.is_late_night():
                app_stats[app]["score"] += 30
                app_stats[app]["alerts"].add("Late-Night Scrolling (12AM-4AM)")
                flagged_apps.add(app)

    return app_stats, category_minutes, flagged_apps


def get_habit_status(score):
    """Decision Tree classification for Habit Status (EL Activity 5)."""
    if score >= 70:
        return "OVERUSE ALERT"
    elif score >= 30:
        return "MODERATE"
    return "BALANCED"


def export_habit_report(app_stats, filename="habit_report.csv"):
    """Exports ranked apps with Distraction Scores to habit_report.csv."""
    sorted_apps = sorted(app_stats.items(), key=lambda x: x[1]["score"], reverse=True)

    with open(filename, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["App_Name", "Category", "Total_Minutes", "Total_Opens",
                         "Distraction_Score", "Habit_Status", "Triggered_Alerts"])
        for app, data in sorted_apps:
            status = get_habit_status(data["score"])
            alerts_text = "; ".join(sorted(data["alerts"])) if data["alerts"] else "None"
            writer.writerow([app, data["category"], data["minutes"], data["opens"],
                             data["score"], status, alerts_text])

    print(f"[SUCCESS] Habit report exported to '{filename}'.")


def generate_category_chart(category_minutes, filename="screen_time_chart.png"):
    """Saves a bar chart of total screen time by category (EL Activity 7)."""
    categories = list(category_minutes.keys())
    minutes = list(category_minutes.values())

    plt.figure(figsize=(8, 5))
    bars = plt.bar(categories, minutes, color=["#4caf50", "#ff9800", "#f44336", "#2196f3"], width=0.5)
    plt.title("Personal Screen-Time Distribution by App Category", fontsize=13, fontweight="bold")
    plt.xlabel("App Category", fontsize=11)
    plt.ylabel("Total Screen Time (Minutes)", fontsize=11)
    plt.ylim(0, max(minutes + [10]) + 60)
    plt.grid(axis="y", linestyle="--", alpha=0.5)

    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width() / 2, height + 8, f"{height}m",
                 ha="center", va="bottom", fontweight="bold")

    plt.tight_layout()
    plt.savefig(filename)
    plt.close()
    print(f"[SUCCESS] Screen-time chart saved to '{filename}'.")
