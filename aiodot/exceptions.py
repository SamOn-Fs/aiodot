class AiodotError(Exception):
    pass


class AuthenticationError(AiodotError):
    pass


class PermissionError(AiodotError):
    pass


class NotFoundError(AiodotError):
    pass


class ValidationError(AiodotError):
    pass


class RateLimitError(AiodotError):
    pass