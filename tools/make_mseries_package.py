"""Derive the unified M-series package from a stamped Release package.

One package binds every product in the INF Models section (05AC:1902, 1903 and
1905). It reuses the built SYS under the file and service name
SidelineAppleNcmMSeries, because a package that kept the original service name
could share an already loaded old image. Does not sign, catalog or install
anything.
"""
import argparse
import re
import shutil
from pathlib import Path

STEM, UNIFIED = 'SidelineAppleNcm1902', 'SidelineAppleNcmMSeries'
PIDS = ('1902', '1903', '1905')


def mseries_inf(text):
    lines = [x.split(';', 1)[0].strip().upper() for x in text.splitlines()]
    for pid in PIDS:
        if sum(x.endswith(r'USB\VID_05AC&PID_' + pid) for x in lines) != 1:
            raise ValueError('expected exactly one model line for ' + pid)
    result = '\r\n'.join(text.splitlines()) + '\r\n'
    return re.sub(re.escape(STEM), UNIFIED, result, flags=re.I)


def read_inf(path):
    raw = path.read_bytes()
    return raw.decode('utf-16' if raw[:2] in (b'\xff\xfe', b'\xfe\xff') else 'utf-8-sig')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--inf-only', action='store_true',
                        help='derive only the INF, for portable tests without a built SYS')
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=False)
    inf = mseries_inf(read_inf(args.source/(STEM + '.inf')))
    (args.output/(UNIFIED + '.inf')).write_bytes(inf.encode('ascii'))
    if not args.inf_only:
        shutil.copyfile(args.source/(STEM + '.sys'), args.output/(UNIFIED + '.sys'))


if __name__ == '__main__':
    main()
