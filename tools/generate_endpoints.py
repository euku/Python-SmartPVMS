#!/usr/bin/env python3
"""Generate src/smartpvms/endpoints.py from tools/endpoints.json.

    python3 tools/generate_endpoints.py tools/endpoints.json src/smartpvms/endpoints.py
"""
from __future__ import annotations

import json
import keyword
import re
import sys
from collections import defaultdict

SUFFIXES = ('ServiceHttpApi', 'HttpServiceApi', 'ServiceApi', 'HttpApi', 'Api')
GROUP_ALIASES = {'RequestApi': 'app'}


def snake(name: str) -> str:
    name = re.sub(r'[^0-9A-Za-z]+', '_', name)
    name = re.sub(r'([a-z0-9])([A-Z])', r'\1_\2', name)
    name = re.sub(r'([A-Z]+)([A-Z][a-z])', r'\1_\2', name)
    name = re.sub(r'_+', '_', name).strip('_').lower()
    if not name or name[0].isdigit():
        name = 'p_' + name
    if keyword.iskeyword(name) or name in ('self', 'params', 'body', 'form', 'files', 'headers', 'url'):
        name += '_'
    return name


def group_attr(group: str) -> str:
    if group in GROUP_ALIASES:
        return GROUP_ALIASES[group]
    for suffix in SUFFIXES:
        if group.endswith(suffix) and group != suffix:
            group = group[:-len(suffix)]
            break
    return snake(group)


def method_name(e: dict) -> str:
    """snake_case of the app's method name; obfuscated short names are replaced by the path."""
    if len(e['name']) > 2 or not e['path']:
        return snake(e['name'])
    segments = [s for s in re.split(r'[/{}]', e['path']) if s and not re.fullmatch(r'v\d+', s)]
    return snake('_'.join(segments[-2:]) if segments else e['name'])


def class_name(attr: str) -> str:
    return ''.join(p.capitalize() for p in attr.split('_')) + 'Endpoints'


def py_literal(value) -> str:
    return json.dumps(value, ensure_ascii=False)


def method_code(e: dict, py_name: str) -> str:
    args, call_query, call_headers, call_form = [], [], [], []
    url_arg = None
    path = e['path'] or ''
    has = defaultdict(bool)
    used = set()

    def unique(n):
        base, k = n, 2
        while n in used:
            n = f'{base}_{k}'
            k += 1
        used.add(n)
        return n

    path_subs = []
    for p in e['params']:
        kind, key = p['kind'], p.get('name')
        if kind == 'url':
            url_arg = unique('url')
            args.append(f'{url_arg}: str')
        elif kind == 'path':
            n = unique(snake(key or 'path'))
            args.append(f'{n}: str')
            path_subs.append((key, n))
        elif kind == 'query':
            n = unique(snake(key or 'query'))
            call_query.append((key, n))
        elif kind == 'header':
            n = unique(snake(key or 'header'))
            call_headers.append((key, n))
        elif kind == 'field':
            n = unique(snake(key or 'field'))
            call_form.append((key, n))
        else:
            has[kind] = True
    kw = []
    for key, n in call_query + call_headers + call_form:
        kw.append(f'{n}: Any = None')
    if has['query_map'] or has['query_name']:
        kw.append('params: dict[str, Any] | list[tuple[str, Any]] | None = None')
    if has['body']:
        kw.append('body: Any = None')
    if has['field_map'] or call_form:
        kw.append('form: dict[str, Any] | None = None')
    if has['part'] or has['part_map'] or 'multipart' in e['flags']:
        kw.append('files: Any = None')
    if has['header_map']:
        kw.append('headers: dict[str, str] | None = None')
    signature = ', '.join(['self'] + args + (['*'] + kw if kw else []))

    raw = 'ResponseBody' in e['returns'] or 'Response<' in e['returns'] and 'BaseResponse' not in e['returns']
    doc = [f'{e["http"]} {path or "<url>"}', '', f'App: ``{e["group"]}.{e["name"]}`` → ``{e["returns"]}``']
    for p in e['params']:
        if p.get('fields'):
            doc.append('')
            doc.append(f'Body ``{p["type"]}``: ' + ', '.join(f'``{f["name"]}``' for f in p['fields']))
    if raw:
        doc.append('')
        doc.append('Returns the raw :class:`requests.Response`.')

    lines = [f'    def {py_name}({signature}) -> Any:', '        """' + '\n'.join([doc[0]] + [('        ' + d) if d else '' for d in doc[1:]]) + '\n        """']
    if url_arg:
        lines.append(f'        target = {url_arg}')
    else:
        target = py_literal(path)
        if path_subs:
            lines.append(f'        target = {target}')
            for key, n in path_subs:
                lines.append(f'        target = target.replace({py_literal("{" + key + "}")}, quote(str({n}), safe=""))')
        else:
            lines.append(f'        target = {target}')
    q_expr = 'None'
    if call_query or has['query_map'] or has['query_name']:
        lines.append('        query: list[tuple[str, Any]] = []')
        for key, n in call_query:
            lines.append(f'        _add(query, {py_literal(key)}, {n})')
        if has['query_map'] or has['query_name']:
            lines.append('        _extend(query, params)')
        q_expr = 'query or None'
    h_expr = 'None'
    if call_headers or has['header_map']:
        lines.append('        hdrs: dict[str, str] = dict(headers or {})' if has['header_map'] else '        hdrs: dict[str, str] = {}')
        for key, n in call_headers:
            lines.append(f'        if {n} is not None:')
            lines.append(f'            hdrs[{py_literal(key)}] = str({n})')
        h_expr = 'hdrs or None'
    f_expr = 'None'
    if call_form or has['field_map']:
        lines.append('        data: dict[str, Any] = dict(form or {})' if (has['field_map'] or call_form) else '')
        for key, n in call_form:
            lines.append(f'        if {n} is not None:')
            lines.append(f'            data[{py_literal(key)}] = {n}')
        f_expr = 'data or None'
    call = [f'{py_literal(e["http"])}', 'target', f'params={q_expr}']
    if has['body']:
        call.append('json=body')
    if f_expr != 'None':
        call.append(f'data={f_expr}')
    if 'files: Any = None' in kw:
        call.append('files=files')
    if h_expr != 'None':
        call.append(f'headers={h_expr}')
    if raw:
        call.append('raw=True')
    lines.append(f'        return self._c.request({", ".join(call)})')
    return '\n'.join(lines)


def main(src: str, out: str) -> None:
    catalog = json.load(open(src, encoding='utf-8'))
    groups: dict[str, list[dict]] = defaultdict(list)
    for e in catalog['endpoints']:
        groups[group_attr(e['group'])].append(e)

    parts = [f'''"""Generated from tools/endpoints.json (FusionSolar app {catalog.get("app_version", "")}). Do not edit.

One method per HTTP endpoint of the app, grouped like the app's API interfaces.
The methods return the decoded JSON as the server sends it (or the raw response
for downloads). Most endpoints are untested; parameter names are those of the app.
Regenerate with tools/generate_endpoints.py.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any
from urllib.parse import quote

if TYPE_CHECKING:
    from .client import Client


def _add(query: list[tuple[str, Any]], key: str, value: Any) -> None:
    if value is None:
        return
    if isinstance(value, (list, tuple, set)):
        query.extend((key, v) for v in value)
    else:
        query.append((key, value))


def _extend(query: list[tuple[str, Any]], params: Any) -> None:
    if not params:
        return
    items = params.items() if isinstance(params, dict) else params
    for key, value in items:
        _add(query, key, value)
''']
    index = []
    total = 0
    for attr in sorted(groups):
        cls = class_name(attr)
        app_groups = sorted({e['group'] for e in groups[attr]})
        parts.append(f'\n\nclass {cls}:\n    """Endpoints of ``{", ".join(app_groups)}``."""\n\n'
                     f'    def __init__(self, client: Client):\n        self._c = client\n')
        names = set()
        for e in sorted(groups[attr], key=lambda x: (method_name(x), x['path'] or '', x['http'])):
            n = method_name(e)
            base, k = n, 2
            while n in names:
                n = f'{base}_{k}'
                k += 1
            names.add(n)
            parts.append('\n' + method_code(e, n) + '\n')
            index.append((attr, n, e['http'], e['path']))
            total += 1
        index_attr = attr
    parts.append('\n\nclass Endpoints:\n    """All endpoints of the app, grouped."""\n\n'
                 '    def __init__(self, client: Client):\n')
    for attr in sorted(groups):
        parts.append(f'        self.{attr} = {class_name(attr)}(client)\n')
    parts.append('\n\n#: (group, method, http method, path) of every generated endpoint\nENDPOINTS: list[tuple[str, str, str, str | None]] = [\n')
    for row in index:
        parts.append(f'    {row!r},\n')
    parts.append(']\n')
    with open(out, 'w', encoding='utf-8') as fh:
        fh.write(''.join(parts))
    print(f'{total} methods in {len(groups)} groups -> {out}')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
