#!/usr/bin/env python3
"""Add household chores to your Habitica account as repeating Dailies.

Preview only, nothing is sent:

    python add_chores.py
    python add_chores.py --rooms kitchen --energy low medium

Really add them, with the User ID and API token from your Habitica settings:

    HABITICA_USER_ID=...  HABITICA_API_TOKEN=...  python add_chores.py --send

Your token is like a password. It is read from the environment, sent only to
habitica.com and never saved. Standard library only.
"""
import argparse
import csv
import json
import os
import pathlib
import re
import sys
import urllib.error
import urllib.request

HERE = pathlib.Path(__file__).parent
URL = "https://habitica.com/api/v3/tasks/user"
LEVELS = ["low", "medium", "high"]
DIFFICULTY = {"low": 0.1, "medium": 1, "high": 1.5}  # Trivial, Easy, Medium


def load(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def select(chores, rooms=(), energy=()):
    rooms = {r.lower() for r in rooms}
    return [c for c in chores
            if (not rooms or c["room"].lower() in rooms) and (not energy or c["energy"] in energy)]


def to_daily(chore):
    slug = re.sub(r"[^a-z0-9]+", "-", f"{chore['room']} {chore['task']}".lower()).strip("-")
    return {
        "type": "daily",
        "text": f"{chore['room']}: {chore['task']}",
        "alias": f"chore-{slug}",  # unique per account
        "priority": DIFFICULTY[chore["energy"]],
        "frequency": "daily",
        "everyX": int(chore["every_days"]),
    }


def send(tasks, user, token, url=URL):
    """One request for the whole list, to stay far from the rate limit."""
    request = urllib.request.Request(url, data=json.dumps(tasks).encode("utf-8"), method="POST", headers={
        "Content-Type": "application/json",
        "x-api-user": user,
        "x-api-key": token,
        "x-client": f"{user}-add-chores",
    })
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            data = json.load(response)["data"]
            return data if isinstance(data, list) else [data]
    except urllib.error.HTTPError as error:
        try:
            message = json.load(error).get("message", "")
        except ValueError:
            message = ""
        sys.exit(f"Habitica answered {error.code}. {message}\n"
                 "Check your Dailies before you try again. A chore that is already there is refused.")
    except urllib.error.URLError as error:
        sys.exit(f"Could not reach Habitica: {error.reason}")


def main():
    p = argparse.ArgumentParser(description="Add household chores to Habitica as Dailies.")
    p.add_argument("--rooms", nargs="+", default=[], metavar="ROOM", help='for example kitchen "living room"')
    p.add_argument("--energy", nargs="+", default=["low"], choices=LEVELS, help="default: low")
    p.add_argument("--chores", type=pathlib.Path, default=HERE / "chores.csv")
    p.add_argument("--send", action="store_true", help="add them for real")
    a = p.parse_args()

    tasks = [to_daily(c) for c in select(load(a.chores), a.rooms, a.energy)]
    if not tasks:
        sys.exit("No chore matches these filters.")
    for t in tasks:
        print(f"{t['text']}  (every {t['everyX']} day{'s' if t['everyX'] > 1 else ''})")
    if not a.send:
        print(f"\nPreview: {len(tasks)} Dailies. Add --send to create them.")
        return
    user, token = os.environ.get("HABITICA_USER_ID"), os.environ.get("HABITICA_API_TOKEN")
    if not user or not token:
        sys.exit("Set HABITICA_USER_ID and HABITICA_API_TOKEN first.")
    print(f"\nAdded {len(send(tasks, user, token))} Dailies.")


if __name__ == "__main__":
    main()
