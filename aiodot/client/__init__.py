from .base import MyDotClientBase
from .profile import ProfileMixin
from .social import SocialMixin
from .dots import DotsMixin
from .feed import FeedMixin
from .notifications import NotificationsMixin
from .bookmarks import BookmarksMixin
from .trending import TrendingMixin
from .composer import ComposerMixin
from .threads import ThreadsMixin
from .donations import DonationsMixin
from .nft import NftMixin
from .search import SearchMixin
from .message import MessageHttpMixin, MessageWebSocketMixin


class MyDotClient(
    MyDotClientBase,
    ProfileMixin,
    SocialMixin,
    DotsMixin,
    FeedMixin,
    NotificationsMixin,
    BookmarksMixin,
    TrendingMixin,
    ComposerMixin,
    ThreadsMixin,
    DonationsMixin,
    NftMixin,
    SearchMixin,
    MessageHttpMixin,
    MessageWebSocketMixin,
):
    pass