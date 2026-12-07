"""Build against two immutable exact kernels. Generated headers live only in a temporary directory."""
from pathlib import Path
import argparse, hashlib, os, subprocess, tempfile, shlex
p=argparse.ArgumentParser()
p.add_argument('study',type=Path)
p.add_argument('binary',type=Path)
a=p.parse_args()
base=a.study.resolve()
def read(path, expected):
    b=(base/path).read_bytes()
    if hashlib.sha256(b).hexdigest()!=expected:raise ValueError(f'kernel hash mismatch: {path}')
    return b.decode()
sampler=read('sampler.cpp','7fc16ad59876d70d64b99ea22ca31f40940dd03bc799519c9cc5ca15a954b551')
soft=read('global-temper/global.cpp','ac2f18157b59ac6092b0752680d946e994a740893a2da8f01d7e10540697eca4')
window=read('eight/windows.cpp','a3212370367d8e13a2848061ac8ffb8b3070d28b2e60aacbba2f9c775a11af8c')
with tempfile.TemporaryDirectory() as work:
    out=Path(work)
    (out/'soft.hpp').write_text(soft[:soft.index('struct Chain{')]+'}\n')
    (out/'windows.hpp').write_text('namespace {\n'+window[window.index('struct Factor{'):window.index('struct State {')]+'}\n')
    subprocess.run([os.getenv('CXX','c++'),'-O3','-std=c++17',*shlex.split(os.getenv('CPPFLAGS','')),
                    '-I'+str(base),'-I'+str(out),str(Path(__file__).resolve().with_name('joined.cpp')),
                    *shlex.split(os.getenv('LDFLAGS','')),'-lmpfr','-lgmpxx','-lgmp','-o',str(a.binary)],check=True)
