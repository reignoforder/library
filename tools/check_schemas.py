#!/usr/bin/env python3
"""Checks the schemas themselves, and that they accept the examples and refuse
the mistakes listed below. Needs `pip install jsonschema` (a virtual
environment is fine). Run from anywhere: check_schemas.py <the library's folder>.
Phase 1 replaces this with the real validator that CI runs on submissions."""
import json, sys, glob, os, copy
from jsonschema import Draft7Validator
from referencing import Registry, Resource
root = sys.argv[1]
schemas = {}
for f in glob.glob(os.path.join(root, 'schema', '*.json')):
    s = json.load(open(f)); schemas[s['$id']] = s
registry = Registry().with_resources([(k, Resource.from_contents(v)) for k, v in schemas.items()])
def v(name): return Draft7Validator(schemas[name], registry=registry)
def errors(name, doc): return [e.message for e in v(name).iter_errors(doc)]
def load(p): return json.load(open(os.path.join(root, p)))
for name in schemas: Draft7Validator.check_schema(schemas[name])
ok = True
def expect(label, errs, good):
    global ok
    if bool(errs) == good: ok = False; print('WRONG', label, errs[:1])
    else: print('ok   ', label)
expect('example mod.json', errors('mod.schema.json', load('examples/mods/example-mod/mod.json')), True)
expect('example version', errors('version.schema.json', load('examples/mods/example-mod/1.0.0.json')), True)
expect('example revoked', errors('revoked.schema.json', load('examples/revoked.json')), True)
expect('example index', errors('index.schema.json', load('examples/index.json')), True)
expect('example sig', errors('signature.schema.json', load('examples/index.json.sig')), True)
# things that must be refused
m = load('examples/mods/example-mod/mod.json'); ver = load('examples/mods/example-mod/1.0.0.json'); idx = load('examples/index.json')
def bad(label, schema, doc, edit):
    d = copy.deepcopy(doc); edit(d); expect(label, errors(schema, d), False)
bad('http url', 'version.schema.json', ver, lambda d: d.update(url='http://example.invalid/a.tome'))
bad('uppercase hash', 'version.schema.json', ver, lambda d: d.update(sha256='A'*64))
bad('short hash', 'version.schema.json', ver, lambda d: d.update(sha256='ab'))
bad('size zero', 'version.schema.json', ver, lambda d: d.update(size=0))
bad('size > 256 MiB', 'version.schema.json', ver, lambda d: d.update(size=268435457))
bad('bad semver', 'version.schema.json', ver, lambda d: d.update(version='1.0'))
bad('missing sync', 'version.schema.json', ver, lambda d: d.pop('sync'))
bad('extra field', 'version.schema.json', ver, lambda d: d.update(extra=1))
bad('bad depends id', 'version.schema.json', ver, lambda d: d.update(depends={'Bad Id': '^1'}))
bad('reserved id', 'mod.schema.json', m, lambda d: d.update(id='tome'))
bad('missing signer', 'mod.schema.json', m, lambda d: d.pop('signer'))
bad('bad signer', 'mod.schema.json', m, lambda d: d.update(signer='nope'))
bad('unknown kind', 'mod.schema.json', m, lambda d: d.update(kind='map'))
bad('no authors', 'mod.schema.json', m, lambda d: d.update(authors=[]))
bad('control char in name', 'mod.schema.json', m, lambda d: d.update(name='a\u0007b'))
bad('serial 0', 'index.schema.json', idx, lambda d: d.update(serial=0))
bad('timestamp no Z', 'index.schema.json', idx, lambda d: d.update(expires='2027-01-14T00:00:00'))
bad('no versions', 'index.schema.json', idx, lambda d: d['mods']['example-mod'].update(versions=[]))
bad('bad mod key', 'index.schema.json', idx, lambda d: d['mods'].update({'X': d['mods']['example-mod']}))
bad('short sig', 'signature.schema.json', load('examples/index.json.sig'), lambda d: d.update(signature='AA=='))
sys.exit(0 if ok else 1)
