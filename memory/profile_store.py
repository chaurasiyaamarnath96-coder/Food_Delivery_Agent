import json
import os

PROFILE_FILE = "user_profile.json"

def load_profile():
    if not os.path.exists(
        PROFILE_FILE
    ):
        return {}
    
    with open(
        PROFILE_FILE, "r",
        encoding="utf-8"
    ) as f:
        return json.load(f)


def save_profile(profile):
    with open(
        PROFILE_FILE, "w",
        encoding="utf-8"
    ) as f:
        json.dump(profile, f, indent=4)