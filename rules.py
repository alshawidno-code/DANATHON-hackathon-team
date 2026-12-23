"""Business rules for the DANATHON hackathon team registration scenario."""


def can_register(members, has_designer, hours_before_start):
    """Return True when a team meets the registration rules.

    A team must have 3–5 members, include a designer, and register
    at least 48 hours before the hackathon starts.
    """
    if not isinstance(members, int) or isinstance(members, bool):
        return False
    if not isinstance(has_designer, bool):
        return False
    if not isinstance(hours_before_start, (int, float)) or isinstance(hours_before_start, bool):
        return False

    return 3 <= members <= 5 and has_designer and hours_before_start >= 48


def team_status(members, hours_since_drop):
    """Return active, waiting, or cancelled after a team loses a member.

    Teams below 3 members have 24 hours to find a replacement.
    At exactly 24 hours, the team is cancelled if it is still too small.
    """
    if not isinstance(members, int) or isinstance(members, bool) or members < 0:
        raise ValueError("members must be a non-negative integer")
    if not isinstance(hours_since_drop, (int, float)) or isinstance(hours_since_drop, bool) or hours_since_drop < 0:
        raise ValueError("hours_since_drop must be a non-negative number")

    if members >= 3:
        return "active"
    if hours_since_drop >= 24:
        return "cancelled"
    return "waiting"
