#!/usr/bin/env python3
"""Build tools/endpoints.json: a catalog of the HTTP endpoints of the FusionSolar Android app.

Input is the Java output of JADX (https://github.com/skylot/jadx) for the app's APK:

    jadx -d out --no-res com.huawei.smartpvms.apk
    python3 tools/extract_endpoints.py out/sources tools/endpoints.json
    python3 tools/generate_endpoints.py tools/endpoints.json src/smartpvms/endpoints.py

Only facts about the protocol are extracted (HTTP method, path, parameter names
and the field names of request bodies); no code of the app is copied.

The app is obfuscated, so the Retrofit annotations have short random names. They
are found by their structure; check ANNOTATIONS when a new app version breaks
the extraction (see the retrofit RequestFactory parser in the JADX output).
"""
from __future__ import annotations

import json
import os
import re
import sys
from collections import Counter

# Obfuscated name -> meaning. Valid for app version 2611052204 (2026-11).
METHOD_ANN = {'qz2': 'GET', 'ly5': 'POST', 'my5': 'PUT', 'fn1': 'DELETE', 'cy5': 'PATCH', 'x23': 'HEAD',
              'uo5': 'OPTIONS', 'g33': 'HTTP'}
PARAM_ANN = {'mo8': 'url', 'u46': 'path', 'q07': 'query', 'y07': 'query_name', 'x07': 'query_map', 'w33': 'header',
             'x33': 'header_map', 'iq2': 'field', 'kq2': 'field_map', 'c46': 'part', 'd46': 'part_map', 'i30': 'body',
             'y68': 'tag'}
FLAG_ANN = {'ig5': 'multipart', 'jv2': 'form', 'a43': 'headers'}

CONST_RE = re.compile(r'public static final String (\w+) = "((?:[^"\\]|\\.)*)";')
FIELD_RE = re.compile(r'^\s*(?:@(?:SerializedName|JsonProperty)\("([^"]*)"\)\s*)?'
                      r'(?:private|protected|public)\s+(?!static)(?:final\s+|transient\s+)*([\w<>?,. \[\]]+?)\s+(\w+)\s*(?:=[^;]*)?;')


def load_sources(root: str) -> dict[str, str]:
    sources = {}
    for d, _, fs in os.walk(root):
        for f in fs:
            if f.endswith('.java'):
                p = os.path.join(d, f)
                with open(p, encoding='utf-8', errors='replace') as fh:
                    sources[p] = fh.read()
    return sources


def class_fields(src: str) -> list[dict[str, str]]:
    """Instance fields of a bean (its JSON keys)."""
    fields, pending = [], None
    for line in src.split('\n'):
        a = re.match(r'^\s*@(?:SerializedName|JsonProperty)\("([^"]*)"\)\s*$', line)
        if a:
            pending = a.group(1)
            continue
        m = FIELD_RE.match(line)
        if m and 'static' not in line:
            key, typ, name = m.groups()
            if name != 'serialVersionUID':
                fields.append({'name': key or pending or name, 'type': typ.strip()})
        if line.strip() and not line.strip().startswith('@'):
            pending = None
    seen, result = set(), []
    for f in fields:
        if f['name'] not in seen:
            seen.add(f['name'])
            result.append(f)
    return result


def main(root: str, out: str) -> None:
    sources = load_sources(root)
    consts: dict[str, dict[str, str]] = {}
    classes: dict[str, str] = {}
    for p, s in sources.items():
        cls = os.path.basename(p)[:-5]
        classes.setdefault(cls, p)
        if 'static final String' in s:
            c = dict(CONST_RE.findall(s))
            if c:
                consts.setdefault(cls, {}).update(c)

    ann_re = re.compile(r'^\s*@(' + '|'.join(METHOD_ANN) + r')(?:\(([^)]*)\))?\s*$')
    any_ann = re.compile(r'@(' + '|'.join(METHOD_ANN) + r')\b')
    endpoints = []
    for p, s in sources.items():
        if not re.search(r'\binterface\b', s) or not any_ann.search(s):
            continue
        iface = re.search(r'interface (\w+)', s).group(1)
        src = re.search(r'compiled from: (\w+)\.java', s)
        iface_name = src.group(1) if src else iface
        lines = s.split('\n')
        i = 0
        while i < len(lines):
            m = ann_re.match(lines[i])
            if not m:
                i += 1
                continue
            ann, arg = m.group(1), (m.group(2) or '').strip()
            flags, sig, j = [], '', i + 1
            while j < len(lines):
                l = lines[j].strip()
                fm = re.match(r'@(\w+)', l)
                if fm and fm.group(1) in FLAG_ANN and not sig:
                    flags.append(FLAG_ANN[fm.group(1)])
                    j += 1
                    continue
                sig += ' ' + l
                if ';' in l:
                    break
                j += 1
            http = METHOD_ANN[ann]
            if ann == 'g33':
                mm = re.search(r'method = "(\w+)"', arg)
                http = mm.group(1) if mm else 'GET'
                pm = re.search(r'path = ([\w.]+|"[^"]*")', arg)
                arg = pm.group(1) if pm else ''
            path = None
            if arg.startswith('"'):
                path = arg.strip('"')
            elif arg:
                parts = arg.split('.')
                cls, name = (parts[-2], parts[-1]) if len(parts) > 1 else (iface, parts[-1])
                path = consts.get(cls, {}).get(name) or next((c[name] for c in consts.values() if name in c), None)
            sm = re.search(r'^\s*(?:public\s+|abstract\s+|default\s+)*(.*?)\s+(\w+)\((.*)\);', sig)
            i = j + 1
            if not sm:
                continue
            ret, name, params_s = sm.groups()
            params = []
            for pm in re.finditer(r'@(\w+)(?:\(([^)]*)\))?\s+([\w<>?,. \[\]]+?)\s+(\w+)\s*(?:,|$)', params_s):
                a, aarg, ptype, _ = pm.groups()
                key = None
                if aarg:
                    km = re.search(r'"([^"]*)"', aarg)
                    if km:
                        key = km.group(1)
                    else:
                        cm = re.search(r'([\w.]+)', aarg)
                        cparts = cm.group(1).split('.') if cm else []
                        if cparts:
                            cname = cparts[-1]
                            key = (consts.get(cparts[-2], {}).get(cname) if len(cparts) > 1 else None) \
                                or next((c[cname] for c in consts.values() if cname in c), None)
                param = {'kind': PARAM_ANN.get(a, a), 'name': key, 'type': ptype.strip()}
                if param['kind'] == 'body':
                    base = re.sub(r'<.*', '', param['type']).split('.')[-1]
                    if base in classes and base not in ('Map', 'List', 'Object', 'String', 'RequestBody'):
                        param['fields'] = class_fields(sources[classes[base]])
                params.append(param)
            endpoints.append({'group': iface_name, 'name': name, 'http': http, 'path': path, 'flags': flags,
                              'params': params, 'returns': ret.strip()})

    endpoints.sort(key=lambda e: (e['group'], e['name'], e['path'] or ''))
    with open(out, 'w', encoding='utf-8') as fh:
        json.dump({'app_version': os.environ.get('APP_VERSION', ''), 'endpoints': endpoints}, fh, indent=1,
                  ensure_ascii=False)
    print(len(endpoints), 'endpoints,', len({(e['http'], e['path']) for e in endpoints}), 'unique,',
          dict(Counter(e['http'] for e in endpoints)))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
