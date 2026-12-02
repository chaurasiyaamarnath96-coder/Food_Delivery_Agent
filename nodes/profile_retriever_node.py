from memory.profile_store import (
    load_profile
)


def retrieve_profile(
    state
):

    profile = (
        load_profile()
    )

    return {
        "user_profile":
            profile
    }