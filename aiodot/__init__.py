"""
aiodot - Async Python client for MyDot.one social platform.
Build bots, automation, and tools with ease.

License: MIT
Version: 1.3.0
"""

from .client import MyDotClient
from .auth import MyDotAuth, Session
from .wallet import WalletManager
from .objects import (
    User,
    Dot,
    Notification,
    Thread,
    ThreadView,
    ChatMessage,
    Conversation,
    MintEstimate,
    NftMintResult,
)

__version__ = "1.3.0"
__license__ = "MIT"

__all__ = [
    "MyDotClient",
    "MyDotAuth",
    "Session",
    "WalletManager",
    "User",
    "Dot",
    "Notification",
    "Thread",
    "ThreadView",
    "ChatMessage",
    "Conversation",
    "MintEstimate",
    "NftMintResult",
]