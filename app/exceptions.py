"""Custom exceptions for the application"""


class BadRequestException(Exception):
    """Bad request exception"""
    pass


class UnauthorizedException(Exception):
    """Unauthorized exception"""
    pass


class ForbiddenException(Exception):
    """Forbidden exception"""
    pass


class NotFoundException(Exception):
    """Not found exception"""
    pass


class ConflictException(Exception):
    """Conflict exception"""
    pass
