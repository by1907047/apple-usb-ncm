"""Derive a side-by-side pilot package from a stamped Release package.

The pilot reuses the built SYS under another file and service name and drops
product 1902, so a working MacBook Pro installation is never rebound. A second
package with the same service name would share the already loaded old image.
Does not sign, catalog or install anything.
"""
import argparse
import re
import shutil
from pathlib import Path

STEM, PILOT = 'SidelineAppleNcm1902', 'SidelineAppleNcmMSeries'
EXCLUDED = r'USB\VID_05AC&PID_1902'


def pilot_inf(text):
    lines = [x for x in text.splitlines() if not x.strip().upper().endswith(EXCLUDED)]
    if len(lines) != len(text.splitlines()) - 1:
        raise ValueError('expected exactly one 1902 model line')
    result = '\r\n'.join(lines) + '\r\n'
    result = re.sub(re.escape(STEM), PILOT, result, flags=re.I)
    for old, new in (('DeviceDesc="Apple USB NCM Network Adapter"',
                      'DeviceDesc="Apple USB NCM Network Adapter (M-series pilot)"'),
                     ('ServiceDesc="Apple USB NCM Driver"',
                      'ServiceDesc="Apple USB NCM Driver (M-series pilot)"')):
        if result.count(old) != 1:
            raise ValueError('missing INF string: ' + old)
        result = result.replace(old, new)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    raw = (args.source/(STEM + '.inf')).read_bytes()
    encoding = 'utf-16' if raw[:2] in (b'\xff\xfe', b'\xfe\xff') else 'utf-8-sig'
    args.output.mkdir(parents=True, exist_ok=False)
    (args.output/(PILOT + '.inf')).write_bytes(pilot_inf(raw.decode(encoding)).encode('ascii'))
    shutil.copyfile(args.source/(STEM + '.sys'), args.output/(PILOT + '.sys'))


if __name__ == '__main__':
    main()
