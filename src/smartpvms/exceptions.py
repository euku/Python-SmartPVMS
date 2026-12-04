"""Exceptions raised by python-smartpvms."""

from __future__ import annotations

from typing import Any


class SmartPVMSError(Exception):
    """Base class for all errors of this library."""


class LoginError(SmartPVMSError):
    """The login was rejected by the server.

    ``exception_id`` carries the server's reason, e.g.
    ``user.login.user_or_value_invalid``. Do not retry blindly: repeated
    failures can trigger a captcha or lock the account.
    """

    def __init__(self, exception_id: str | None, message: str | None = None,
                 response: dict[str, Any] | None = None):
        self.exception_id = exception_id
        self.response = response
        super().__init__(message or f'login failed: {exception_id}')


class VerificationRequired(LoginError):
    """The server asks for a verification code (captcha) or a second factor."""


class SessionExpired(SmartPVMSError):
    """The session is no longer valid and could not be renewed."""


class ApiError(SmartPVMSError):
    """A request was answered with an error."""

    def __init__(self, message: str, status_code: int | None = None,
                 exception_id: str | None = None, payload: Any = None):
        self.status_code = status_code
        self.exception_id = exception_id
        self.payload = payload
        super().__init__(message)
