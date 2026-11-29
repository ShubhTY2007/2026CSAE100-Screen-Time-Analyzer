# Step 4: main.py
# Purpose: Interactive CLI Menu with exception handling
# Run this file to launch the Personal Screen-Time & App Distraction Analyzer

from usage_generator import generate_sample_logs
from models import load_usage_logs
from analyzer import (
    analyze_screen_time,
    get_habit_status,
    export_habit_report,
    generate_category_chart,
)


def show_menu():
    print("\n" + "=" * 54)
    print("   PERSONAL SCREEN-TIME & APP DISTRACTION ANALYZER")
    print("=" * 54)
    print("1. Generate Sample Phone Usage Logs (screen_time_logs.csv)")
    print("2. Analyze Habits, Export Report & Save Category Chart")
    print("3. Preview Parsed App Objects (OOP Polymorphism Demo)")
    print("4. Exit")
    print("=" * 54)


def main():
    while True:
        show_menu()
        try:
            choice = int(input("Select an option (1-4): "))

            if choice == 1:
                generate_sample_logs("screen_time_logs.csv")

            elif choice == 2:
                records = load_usage_logs("screen_time_logs.csv")
                app_stats, category_minutes, flagged_apps = analyze_screen_time(records)

                print(f"\n--- Analysis Complete: {len(records)} Usage Logs Scanned ---")
                print(f"Flagged Distracting Apps ({len(flagged_apps)}): {', '.join(sorted(flagged_apps))}")
                for app, info in sorted(app_stats.items(), key=lambda x: x[1]["score"], reverse=True):
                    status = get_habit_status(info["score"])
                    print(f" -> {app:<12} | {info['minutes']:<4} mins | Score: {info['score']:<3} | {status}")

                export_habit_report(app_stats, "habit_report.csv")
                generate_category_chart(category_minutes, "screen_time_chart.png")

            elif choice == 3:
                records = load_usage_logs("screen_time_logs.csv")
                print("\n--- OOP Method Overriding Demo (First 5 Records) ---")
                for rec in records[:5]:
                    print(" ", rec.get_summary())

            elif choice == 4:
                print("Exiting Screen-Time Analyzer. Stay focused!")
                break
            else:
                print("[ERROR] Please enter a valid number between 1 and 4.")

        except ValueError:
            print("[ERROR] Invalid input! Please type a digit (1-4).")
        except FileNotFoundError:
            print("[ERROR] 'screen_time_logs.csv' not found! Run Option 1 first.")


if __name__ == "__main__":
    main()
