from typing import Set

VALID_REPLY_PERMISSIONS: Set[str] = {"everyone", "following", "mentioned", "nobody"}
VALID_DOT_TYPES: Set[str] = {"dot", "reply", "repost", "quote"}
VALID_PROFILE_VISIBILITY: Set[str] = {"public", "private"}


def validate_reply_permission(permission: str) -> None:
    if permission not in VALID_REPLY_PERMISSIONS:
        raise ValueError(
            f"permission must be one of {VALID_REPLY_PERMISSIONS}, got '{permission}'"
        )


def validate_dot_type(dot_type: str) -> None:
    if dot_type not in VALID_DOT_TYPES:
        raise ValueError(
            f"dot_type must be one of {VALID_DOT_TYPES}, got '{dot_type}'"
        )


def validate_profile_visibility(visibility: str) -> None:
    if visibility not in VALID_PROFILE_VISIBILITY:
        raise ValueError(
            f"visibility must be one of {VALID_PROFILE_VISIBILITY}, got '{visibility}'"
        )


def validate_limit(limit: int, min_val: int = 1, max_val: int = 100) -> None:
    if not isinstance(limit, int):
        raise TypeError(f"limit must be int, got {type(limit).__name__}")
    if limit < min_val or limit > max_val:
        raise ValueError(f"limit must be between {min_val} and {max_val}")


def validate_offset(offset: int) -> None:
    if not isinstance(offset, int):
        raise TypeError(f"offset must be int, got {type(offset).__name__}")
    if offset < 0:
        raise ValueError("offset must be non-negative")