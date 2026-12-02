"""Export existing activities to activities.csv in bulk-rename format."""

import csv
from pathlib import Path

from strava_activities import fetch_all_activities

ACTIVITIES_FILE = Path("activities.csv")


def run(session):
    if ACTIVITIES_FILE.exists() and input(
        f"{ACTIVITIES_FILE} already exists. Overwrite it? [y/N] "
    ).strip().lower() != "y":
        return print("Export cancelled.")

    activities = fetch_all_activities(session)
    with ACTIVITIES_FILE.open("w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(("activity_number", "new_name"))
        writer.writerows(
            (number, activity["name"])
            for number, activity in enumerate(activities, start=1)
        )
    print(f"Saved {len(activities)} activities to {ACTIVITIES_FILE}.")
