"""Offline tests of the generated endpoint layer."""

from __future__ import annotations

import inspect
import json
import os
import unittest

from smartpvms import ENDPOINTS, SmartPVMS
from smartpvms.endpoints import Endpoints

from test_client import LOGIN_OK, FakeResponse, FakeSession

CATALOG = os.path.join(os.path.dirname(__file__), '..', 'tools', 'endpoints.json')


def api_with(*responses):
    s = FakeSession(FakeResponse(payload=LOGIN_OK), *responses)
    return SmartPVMS('u', 'p', session=s), s


class EndpointLayerTests(unittest.TestCase):
    def test_every_catalog_entry_is_generated(self):
        with open(CATALOG, encoding='utf-8') as fh:
            catalog = json.load(fh)['endpoints']
        self.assertEqual(len(ENDPOINTS), len(catalog))
        api = SmartPVMS('u', 'p', session=FakeSession())
        for group, method, http, path in ENDPOINTS:
            self.assertTrue(callable(getattr(getattr(api.endpoints, group), method)), (group, method))

    def test_method_names_are_unique_per_group(self):
        seen = set()
        for group, method, _, _ in ENDPOINTS:
            self.assertNotIn((group, method), seen)
            seen.add((group, method))

    def test_query_map(self):
        api, s = api_with(FakeResponse(payload={'data': {}}))
        api.endpoints.app.query_device_history_data(params=[('signalIds', '1'), ('signalIds', '2'), ('deviceDn', 'NE=1')])
        method, url, kw = s.calls[1]
        self.assertEqual(method, 'GET')
        self.assertTrue(url.endswith('/rest/pvms/web/device/v1/device-history-data'))
        self.assertEqual(kw['params'], [('signalIds', '1'), ('signalIds', '2'), ('deviceDn', 'NE=1')])

    def test_named_query_skips_none(self):
        api, s = api_with(FakeResponse(payload=True))
        api.endpoints.app.query_live_data_support(domain_dn='NE=1')
        self.assertEqual(s.calls[1][2]['params'], [('domainDn', 'NE=1')])

    def test_body(self):
        api, s = api_with(FakeResponse(payload={'data': {'list': []}}))
        api.endpoints.app.query_station_list(body={'curPage': 1})
        method, _, kw = s.calls[1]
        self.assertEqual(method, 'POST')
        self.assertEqual(kw['json'], {'curPage': 1})

    def test_path_parameter_is_quoted(self):
        api, s = api_with(FakeResponse(payload={}))
        api.endpoints.user.vercode_path(path='a/b')
        self.assertTrue(s.calls[1][1].endswith('/images/vercode/a%2Fb'))

    def test_signatures_have_no_positional_surprises(self):
        for name, cls in inspect.getmembers(inspect.getmodule(Endpoints), inspect.isclass):
            if not name.endswith('Endpoints') or name == 'Endpoints':
                continue
            for mname, fn in inspect.getmembers(cls, inspect.isfunction):
                if mname.startswith('_'):
                    continue
                for p in list(inspect.signature(fn).parameters.values())[1:]:
                    self.assertIn(p.kind, (p.POSITIONAL_OR_KEYWORD, p.KEYWORD_ONLY), (name, mname))


if __name__ == '__main__':
    unittest.main()
