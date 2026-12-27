#!/usr/bin/env python3
"""Make index.html from the first Keaton page and the changes in changes.py.
usage: python3 source/build.py [OUT.html]"""
import sys, hashlib, pathlib, re, shutil, subprocess
here = pathlib.Path(__file__).resolve().parent
WANT = '891e8b4452e21a69c7767a6fba3ac22fecef13a0f60046aadc659a1ce021dca8'  # SHA-256 of first-page.html
raw = (here / 'first-page.html').read_bytes()
assert hashlib.sha256(raw).hexdigest() == WANT, 'first-page.html has changed'
s = raw.decode()
ns = {'CODEC': (here / 'codec.js').read_text().strip()}
exec((here / 'changes.py').read_text(), ns)
for old, new in ns['CHANGES']:
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)
if shutil.which('node'):  # a page that doesn't parse must not get out
    for js in re.findall(r'<script>(.*?)</script>', s, re.S):
        if len(js) < 200000:
            subprocess.run(['node', '--check', '-'], input=js.encode(), check=True)
out = s.encode()
(pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else here.parent / 'index.html').write_bytes(out)
print(len(out), 'bytes', hashlib.sha256(out).hexdigest())
