from __future__ import annotations

from datetime import datetime
from typing import Any, Dict, Optional


class User:
    def __init__(
        self,
        user_id: str = "",
        username: str = "",
        display_name: str = "",
        bio: str = "",
        location: str = "",
        website: str = "",
        avatar_url: str = "",
        header_url: str = "",
        followers_count: int = 0,
        following_count: int = 0,
        posts_count: int = 0,
        is_verified: bool = False,
        is_dotone_staff: bool = False,
        account_type: str = "standard",
        profile_visibility: str = "public",
        created_at: str = "",
        email: str = "",
        phone_number: str = "",
        kyc_status: str = "not_requested",
        joined_date: Optional[str] = None,
        last_username_change: Optional[str] = None,
        is_own_profile: bool = False,
        gender: str = "",
        birthdate: str = "",
        default_wallet_address: Optional[str] = None,
        has_nft_username: bool = False,
        is_blocked: bool = False,
        is_muted: bool = False,
        incoming_follow_status: Optional[str] = None,
        follow_status: Optional[str] = None,
        badge_request: Optional[Dict] = None,
        selected_badge: Optional[Dict] = None,
        email_verified: bool = False,
        phone_verified: bool = False,
    ):
        self.user_id = user_id
        self.username = username
        self.display_name = display_name
        self.bio = bio
        self.location = location
        self.website = website
        self.avatar_url = avatar_url
        self.header_url = header_url
        self.followers_count = followers_count
        self.following_count = following_count
        self.posts_count = posts_count
        self.is_verified = is_verified
        self.is_dotone_staff = is_dotone_staff
        self.account_type = account_type
        self.profile_visibility = profile_visibility
        self.created_at = created_at
        self.email = email
        self.phone_number = phone_number
        self.kyc_status = kyc_status
        self.joined_date = joined_date
        self.last_username_change = last_username_change
        self.is_own_profile = is_own_profile
        self.gender = gender
        self.birthdate = birthdate
        self.default_wallet_address = default_wallet_address
        self.has_nft_username = has_nft_username
        self.is_blocked = is_blocked
        self.is_muted = is_muted
        self.incoming_follow_status = incoming_follow_status
        self.follow_status = follow_status
        self.badge_request = badge_request
        self.selected_badge = selected_badge
        self.email_verified = email_verified
        self.phone_verified = phone_verified

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "User":
        viewer = data.get("viewer_context", {})
        return cls(
            user_id=data.get("user_id", data.get("id", "")),
            username=data.get("username", ""),
            display_name=data.get("display_name", data.get("name", "")),
            bio=data.get("bio", ""),
            location=data.get("location", ""),
            website=data.get("website", ""),
            avatar_url=data.get("avatar_url", data.get("avatar", "")),
            header_url=data.get("header_url", data.get("header", "")),
            followers_count=data.get("followers_count", 0),
            following_count=data.get("following_count", 0),
            posts_count=data.get("posts_count", 0),
            is_verified=data.get("is_verified", False),
            is_dotone_staff=data.get("is_dotone_staff", False),
            account_type=data.get("account_type", "standard"),
            profile_visibility=data.get("profile_visibility", "public"),
            created_at=data.get("created_at", ""),
            email=data.get("email", ""),
            phone_number=data.get("phone_number", data.get("phone", "")),
            kyc_status=data.get("kyc_status", "not_requested"),
            joined_date=data.get("joined_date") or data.get("joinedDate"),
            last_username_change=data.get("last_username_change") or data.get("lastUsernameChange"),
            is_own_profile=viewer.get("is_own_profile", False) or data.get("isOwnProfile", False),
            gender=data.get("gender", ""),
            birthdate=data.get("birthdate", ""),
            default_wallet_address=data.get("default_wallet_address"),
            has_nft_username=data.get("has_nft_username", False),
            is_blocked=viewer.get("is_blocked", False) or data.get("is_blocked", False),
            is_muted=viewer.get("is_muted", False) or data.get("is_muted", False),
            incoming_follow_status=data.get("incoming_follow_status"),
            follow_status=data.get("follow_status"),
            badge_request=data.get("badge_request"),
            selected_badge=data.get("selected_badge"),
            email_verified=data.get("email_verified", False),
            phone_verified=data.get("phone_verified", False),
        )

    @property
    def profile_url(self) -> str:
        return f"https://mydot.one/@{self.username}"

    @property
    def joined_date_formatted(self) -> str:
        if not self.joined_date:
            return ""
        try:
            dt = datetime.fromisoformat(self.joined_date.replace("Z", "+00:00"))
            return dt.strftime("%B %Y")
        except (ValueError, TypeError):
            return self.joined_date or ""

    @property
    def is_kyc_verified(self) -> bool:
        return self.kyc_status == "success"

    @property
    def has_badge(self) -> bool:
        return self.selected_badge is not None

    @property
    def badge_name(self) -> str:
        return self.selected_badge.get("name", "") if self.selected_badge else ""

    @property
    def display_name_or_username(self) -> str:
        return self.display_name or self.username

    def __repr__(self) -> str:
        return f"User(@{self.username})"