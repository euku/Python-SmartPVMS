"""Session handling for the SmartPVMS (FusionSolar app) API."""

from __future__ import annotations

import logging
import threading
import time
import uuid
from typing import Any

import requests

from .exceptions import ApiError, LoginError, SessionExpired, VerificationRequired

logger = logging.getLogger(__name__)

DEFAULT_HOST = 'intl.fusionsolar.huawei.com'
LOGIN_PATH = '/rest/neteco/appauthen/v1/smapp/app/token'

# exceptionIds that mean "the session is gone"
_AUTH_EXCEPTIONS = {'framwork.remote.Unauthorized', 'framework.remote.Unauthorized',
                    'unisess.session.invalid', 'neteco.common.session.expired'}
_LOGIN_PAGE_MARKERS = ('/unisess/v1/auth', '/unisess/v1/logout', '/dpcloud/index.html#/login',
                       '/pvmswebsite/login', '/unisso/login')


class Client:
    """A logged-in session against the SmartPVMS backend used by the FusionSolar app.

    The client logs in on first use, follows the region server the login
    names, and renews the session once when the server says it expired
    (refresh token first, then password). It never retries a rejected
    password login, so a wrong password cannot lock the account.

    Use it as a context manager to make sure the session is closed::

        with Client(user, password) as c:
            ...
    """

    def __init__(self, username: str, password: str, *, host: str = DEFAULT_HOST,
                 client_id: str | None = None, timeout: float = 30.0,
                 session: requests.Session | None = None):
        if not username or not password:
            raise ValueError('username and password are required')
        self._username = username
        self._password = password
        self._login_host = host
        self.client_id = client_id or str(uuid.uuid4())
        self.timeout = timeout
        self._http = session or requests.Session()
        self._lock = threading.RLock()
        self._access_token: str | None = None
        self._refresh_token: str | None = None
        self._roarand: str | None = None
        self.region_host: str | None = None
        self.token_expires: str | None = None

    # ------------------------------------------------------------------ lifecycle
    def __enter__(self) -> Client:
        self.login()
        return self

    def __exit__(self, *exc: object) -> None:
        self.logout()

    @property
    def logged_in(self) -> bool:
        return self._access_token is not None

    @property
    def base_url(self) -> str:
        return f'https://{self.region_host or self._login_host}'

    def login(self) -> None:
        """Log in with user name and password."""
        with self._lock:
            body = {'userName': self._username, 'value': self._password, 'grantType': 'password',
                    'appClientId': self.client_id, 'isNeedTwoVerify': False}
            self._store_login(self._post_login(f'https://{self._login_host}', body))
            logger.info('logged in, region host %s', self.region_host)

    def refresh(self) -> bool:
        """Renew the session with the refresh token. Returns False if that is not possible."""
        with self._lock:
            if not self._refresh_token:
                return False
            body = {'grantType': 'refreshtoken', 'orgName': 'default', 'userName': self._username,
                    'appClientId': self.client_id, 'refreshToken': self._refresh_token}
            try:
                self._store_login(self._post_login(self.base_url, body))
            except (LoginError, ApiError, requests.RequestException) as e:
                logger.info('refresh failed: %s', e)
                return False
            logger.info('session refreshed')
            return True

    def logout(self) -> None:
        """End the session on the server. Errors are logged, not raised."""
        with self._lock:
            if not self._access_token:
                return
            try:
                r = self._http.delete(self.base_url + LOGIN_PATH, json={}, headers=self._auth_headers(),
                                      timeout=self.timeout, allow_redirects=False)
                logger.info('logout: http %s', r.status_code)
            except requests.RequestException as e:
                logger.warning('logout failed: %s', e)
            finally:
                self._access_token = self._refresh_token = self._roarand = None

    # ------------------------------------------------------------------ requests
    def get(self, path: str, params: Any = None) -> Any:
        """GET ``path`` on the region server and return the decoded JSON."""
        return self.request('GET', path, params=params)

    def post(self, path: str, json: Any = None, params: Any = None) -> Any:
        """POST ``json`` to ``path`` on the region server and return the decoded JSON."""
        return self.request('POST', path, params=params, json=json)

    def request(self, method: str, path: str, *, params: Any = None, json: Any = None, data: Any = None,
                files: Any = None, headers: dict[str, str] | None = None, raw: bool = False) -> Any:
        """Send a request; log in or renew the session when needed (once).

        :param path: path on the region server, or an absolute URL
        :param params: query parameters (dict or list of pairs; repeated keys allowed)
        :param json: JSON body
        :param data: form fields (``application/x-www-form-urlencoded``)
        :param files: multipart parts, as for :mod:`requests`
        :param headers: extra headers
        :param raw: return the :class:`requests.Response` instead of the decoded JSON (downloads)
        """
        if not self.logged_in:
            self.login()
        kw = dict(params=params, json=json, data=data, files=files, headers=headers, raw=raw)
        try:
            return self._request_once(method, path, **kw)
        except SessionExpired:
            logger.info('session expired, renewing')
            with self._lock:
                if not self.refresh():
                    self._access_token = None
                    self.login()
            return self._request_once(method, path, **kw)

    def _request_once(self, method: str, path: str, *, params: Any, json: Any, data: Any, files: Any,
                      headers: dict[str, str] | None, raw: bool) -> Any:
        if params is not None and isinstance(params, dict):
            params = dict(params)
            params.setdefault('_', int(time.time() * 1000))
        url = path if path.startswith(('http://', 'https://')) else self.base_url + path
        all_headers = self._auth_headers()
        if headers:
            all_headers.update({k: str(v) for k, v in headers.items() if v is not None})
        r = self._http.request(method, url, params=params, json=json, data=data, files=files,
                               headers=all_headers, timeout=self.timeout, allow_redirects=False)
        if r.status_code in (301, 302, 303, 307):
            location = r.headers.get('Location', '')
            if any(m in location for m in _LOGIN_PAGE_MARKERS):
                raise SessionExpired(location)
            raise ApiError(f'unexpected redirect to {location}', r.status_code)
        if r.status_code in (401, 403):
            raise SessionExpired(f'http {r.status_code}')
        if raw:
            if r.status_code >= 400:
                raise ApiError(f'http {r.status_code}', r.status_code, payload=r.text[:500])
            return r
        try:
            payload = r.json()
        except ValueError:
            if 'text/html' in r.headers.get('Content-Type', ''):
                raise SessionExpired('html page instead of json') from None
            raise ApiError(f'no json in response (http {r.status_code})', r.status_code,
                           payload=r.text[:500]) from None
        exception_id = payload.get('exceptionId') if isinstance(payload, dict) else None
        if exception_id in _AUTH_EXCEPTIONS:
            raise SessionExpired(exception_id)
        if r.status_code >= 400:
            raise ApiError(f'http {r.status_code}: {exception_id or r.text[:200]}', r.status_code,
                           exception_id, payload)
        return payload

    # ------------------------------------------------------------------ internals
    def _auth_headers(self) -> dict[str, str]:
        headers = {'Client-Type': 'app', 'appClientId': self.client_id, 'Accept': 'application/json'}
        if self._roarand:
            headers['roarand'] = self._roarand
        if self._access_token:
            headers['Cookie'] = f'dp-session={self._access_token}; bspsession={self._access_token}'
        return headers

    def _post_login(self, base_url: str, body: dict[str, Any]) -> dict[str, Any]:
        r = self._http.post(base_url + LOGIN_PATH, json=body, timeout=self.timeout,
                            headers={'Client-Type': 'app', 'appClientId': self.client_id})
        try:
            payload = r.json()
        except ValueError:
            raise ApiError(f'login: no json (http {r.status_code})', r.status_code) from None
        data = payload.get('data') if isinstance(payload, dict) else None
        if not isinstance(data, dict):
            raise LoginError(None, f'login: unexpected answer (http {r.status_code})', _redact(payload))
        if data.get('accessToken'):
            return data
        exception_id = data.get('exceptionId')
        cls = VerificationRequired if exception_id and ('verify' in exception_id.lower()
                                                        or 'twofactor' in exception_id.lower()) else LoginError
        raise cls(exception_id, response=_redact(payload))

    def _store_login(self, data: dict[str, Any]) -> None:
        self._access_token = data['accessToken']
        self._refresh_token = data.get('refreshToken') or self._refresh_token
        self._roarand = data.get('roaRand') or self._roarand
        self.token_expires = data.get('expires')
        region = data.get('regionFloatIp')
        if region:
            self.region_host = region.removeprefix('https://').rstrip('/')


def _redact(payload: Any) -> Any:
    """Drop secrets from a server answer before it ends up in an exception or log."""
    if isinstance(payload, dict):
        return {k: ('***' if k in ('accessToken', 'refreshToken', 'roaRand') else _redact(v))
                for k, v in payload.items()}
    return payload
