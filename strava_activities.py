"""Shared Strava activity helpers."""

API = "https://www.strava.com/api/v3"


def fetch_all_activities(session):
    activities, page = [], 1
    while True:
        response = session.get(
            f"{API}/athlete/activities",
            params={"per_page": 200, "page": page},
        )
        response.raise_for_status()
        batch = response.json()
        if not batch:
            break
        activities.extend(batch)
        page += 1
    return sorted(activities, key=lambda activity: activity["start_date"])
