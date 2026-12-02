import json

from memory.profile_store import (
    load_profile,
    save_profile
)

from memory.memory_extractor import (
    extract_preferences
)


def memory_extractor(state):

    message = (
        state["messages"][-1]
        .content
    )

    try:

        extracted = (
            extract_preferences(
                message
            )
        )

        memory = json.loads(
            extracted
        )

        profile = (
            load_profile()
        )

        profile.update(
            memory
        )

        save_profile(
            profile
        )

    except:

        pass

    return {}