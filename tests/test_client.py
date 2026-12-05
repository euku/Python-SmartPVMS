"""Offline tests with a fake HTTP session (no network, stdlib unittest only)."""

from __future__ import annotations

import json
import unittest
from datetime import date, datetime, timedelta, timezone
from urllib.parse import parse_qs, urlparse

from smartpvms import (ApiError, LoginError, MeterSignal, SmartPVMS, VerificationRequired)
from smartpvms.models import Sample, to_float

LOGIN_OK = {'code': 0, 'data': {'accessToken': 'AT1', 'refreshToken': 'RT1', 'roaRand': 'RR1',
                                'expires': '3600', 'regionFloatIp': 'uni001eu5.fusionsolar.huawei.com'}}


class FakeResponse:
    def __init__(self, status=200, payload=None, headers=None, text=None):
        self.status_code = status
        self._payload = payload
        self.headers = headers or {'Content-Type': 'application/json'}
        self.text = text if text is not None else json.dumps(payload)

    def json(self):
        if self._payload is None:
            raise ValueError('no json')
        return self._payload


class FakeSession:
    """Answers requests from a queue and records them."""

    def __init__(self, *responses):
        self.responses = list(responses)
        self.calls = []

    def request(self, method, url, **kw):
        self.calls.append((method, url, kw))
        return self.responses.pop(0)

    def post(self, url, **kw):
        return self.request('POST', url, **kw)

    def delete(self, url, **kw):
        return self.request('DELETE', url, **kw)


def history_item(ts, value):
    return {'startTime': ts, 'counterValue': value, 'timeZoneOffset': 60, 'dstOffset': 0, 'period': 300,
            'counterId': 30008, 'dnId': 1}


class LoginTests(unittest.TestCase):
    def test_login_stores_region_and_tokens(self):
        s = FakeSession(FakeResponse(payload=LOGIN_OK))
        api = SmartPVMS('u', 'p', session=s)
        api.login()
        self.assertEqual(api.region_host, 'uni001eu5.fusionsolar.huawei.com')
        method, url, kw = s.calls[0]
        self.assertEqual((method, url), ('POST', 'https://intl.fusionsolar.huawei.com'
                                                 '/rest/neteco/appauthen/v1/smapp/app/token'))
        self.assertEqual(kw['json']['grantType'], 'password')
        self.assertEqual(kw['json']['value'], 'p')

    def test_wrong_password_raises_without_retry(self):
        s = FakeSession(FakeResponse(payload={'code': 0, 'data': {
            'exceptionId': 'user.login.user_or_value_invalid'}}))
        api = SmartPVMS('u', 'p', session=s)
        with self.assertRaises(LoginError) as cm:
            api.get('/x')
        self.assertEqual(cm.exception.exception_id, 'user.login.user_or_value_invalid')
        self.assertEqual(len(s.calls), 1)

    def test_verify_code_required(self):
        s = FakeSession(FakeResponse(payload={'data': {'exceptionId': 'user.login.need_verifycode'}}))
        with self.assertRaises(VerificationRequired):
            SmartPVMS('u', 'p', session=s).login()

    def test_tokens_not_in_exception(self):
        s = FakeSession(FakeResponse(payload={'data': {'exceptionId': 'x', 'refreshToken': 'SECRET'}}))
        with self.assertRaises(LoginError) as cm:
            SmartPVMS('u', 'p', session=s).login()
        self.assertNotIn('SECRET', repr(cm.exception.response))

    def test_requests_carry_session(self):
        s = FakeSession(FakeResponse(payload=LOGIN_OK), FakeResponse(payload={'data': {}}))
        api = SmartPVMS('u', 'p', session=s)
        api.get('/rest/a', params={'x': 1})
        method, url, kw = s.calls[1]
        self.assertEqual(url, 'https://uni001eu5.fusionsolar.huawei.com/rest/a')
        self.assertIn('dp-session=AT1', kw['headers']['Cookie'])
        self.assertEqual(kw['headers']['roarand'], 'RR1')
        self.assertFalse(kw['allow_redirects'])

    def test_expired_session_is_refreshed_once(self):
        refreshed = {'data': dict(LOGIN_OK['data'], accessToken='AT2')}
        s = FakeSession(FakeResponse(payload=LOGIN_OK),
                        FakeResponse(302, headers={'Location': '/unisess/v1/auth?service=x'}),
                        FakeResponse(payload=refreshed),
                        FakeResponse(payload={'data': {'ok': 1}}))
        api = SmartPVMS('u', 'p', session=s)
        self.assertEqual(api.get('/rest/a'), {'data': {'ok': 1}})
        self.assertEqual(s.calls[2][2]['json']['grantType'], 'refreshtoken')
        self.assertIn('dp-session=AT2', s.calls[3][2]['headers']['Cookie'])

    def test_redirect_to_unisso_login_renews_session(self):
        refreshed = {'data': dict(LOGIN_OK['data'], accessToken='AT2')}
        s = FakeSession(FakeResponse(payload=LOGIN_OK),
                        FakeResponse(302, headers={
                            'Location': 'https://eu5.fusionsolar.huawei.com/unisso/login.action'}),
                        FakeResponse(payload=refreshed),
                        FakeResponse(payload={'data': {'ok': 1}}))
        api = SmartPVMS('u', 'p', session=s)
        self.assertEqual(api.get('/rest/a'), {'data': {'ok': 1}})
        self.assertEqual(s.calls[2][2]['json']['grantType'], 'refreshtoken')

    def test_failed_refresh_falls_back_to_password(self):
        s = FakeSession(FakeResponse(payload=LOGIN_OK),
                        FakeResponse(401, payload={}),
                        FakeResponse(payload={'data': {'exceptionId': 'refresh.invalid'}}),
                        FakeResponse(payload={'data': dict(LOGIN_OK['data'], accessToken='AT3')}),
                        FakeResponse(payload={'data': 1}))
        api = SmartPVMS('u', 'p', session=s)
        api.get('/rest/a')
        self.assertEqual(s.calls[3][2]['json']['grantType'], 'password')
        self.assertIn('dp-session=AT3', s.calls[4][2]['headers']['Cookie'])

    def test_logout(self):
        s = FakeSession(FakeResponse(payload=LOGIN_OK), FakeResponse(payload={}))
        with SmartPVMS('u', 'p', session=s) as api:
            pass
        self.assertEqual(s.calls[1][0], 'DELETE')
        self.assertFalse(api.logged_in)

    def test_http_error(self):
        s = FakeSession(FakeResponse(payload=LOGIN_OK), FakeResponse(500, payload={'exceptionId': 'boom'}))
        with self.assertRaises(ApiError) as cm:
            SmartPVMS('u', 'p', session=s).get('/rest/a')
        self.assertEqual(cm.exception.exception_id, 'boom')


class DeviceTests(unittest.TestCase):
    def test_history(self):
        payload = {'data': {'30008': {'pmDataList': [history_item(1796166300, 1000.08),
                                                     history_item(1796166000, 1000.0)], 'total': 2}}}
        s = FakeSession(FakeResponse(payload=LOGIN_OK), FakeResponse(payload=payload))
        api = SmartPVMS('u', 'p', session=s, timezone='Europe/Berlin')
        res = api.devices.history('NE=1', date(2026, 12, 2), [MeterSignal.ACCUMULATED_IMPORT])
        series = res['30008']
        self.assertEqual([x.value for x in series], [1000.0, 1000.08])
        self.assertEqual(series[0].time, datetime(2026, 12, 2, 0, 0, tzinfo=timezone(timedelta(hours=1))))
        self.assertEqual(series[0].period, 300)
        q = parse_qs(urlparse('http://x/?' + '&'.join(f'{k}={v}' for k, v in s.calls[1][2]['params'])).query)
        self.assertEqual(q['signalIds'], ['30008'])
        self.assertEqual(q['deviceDn'], ['NE=1'])
        # noon of the requested day in Europe/Berlin
        self.assertEqual(int(q['date'][0]), int(datetime(2026, 12, 2, 11, tzinfo=timezone.utc).timestamp() * 1000))

    def test_real_kpi(self):
        payload = {'data': {'signals': {'30008': {'id': 30008, 'name': 'Reverse active energy',
                                                  'realValue': '1234.5', 'unit': 'kWh'}}}}
        s = FakeSession(FakeResponse(payload=LOGIN_OK), FakeResponse(payload=payload))
        res = SmartPVMS('u', 'p', session=s).devices.real_kpi('NE=1', ['30008'])
        self.assertEqual(res['30008'].float_value, 1234.5)
        self.assertEqual(res['30008'].unit, 'kWh')


class ModelTests(unittest.TestCase):
    def test_to_float(self):
        self.assertIsNone(to_float('--'))
        self.assertIsNone(to_float(None))
        self.assertIsNone(to_float(1.7976931348623157e308))
        self.assertEqual(to_float('0'), 0.0)
        self.assertEqual(to_float(12), 12.0)

    def test_sample_dst(self):
        s = Sample.from_history({'startTime': 1782900000, 'counterValue': '1', 'timeZoneOffset': 60,
                                 'dstOffset': 60, 'period': 300})
        self.assertEqual(s.time.utcoffset(), timedelta(hours=2))

    def test_sample_milliseconds(self):
        s = Sample.from_history({'startTime': 1796166000000, 'counterValue': 1})
        self.assertEqual(s.time.year, 2026)


if __name__ == '__main__':
    unittest.main()
