from pathlib import Path
import tempfile,subprocess,sys,hashlib
root=Path(sys.argv[1]).resolve();here=Path(__file__).resolve().parent
source=(root/'sheets-eight'/'boundary.cpp').read_bytes()
if hashlib.sha256(source).hexdigest()!='79e65f99d4055b4fc13e52ccce367df51513e143e8c853b8c6928e7d66ac55c2':raise ValueError('wrong pinned kernel')
s=source.decode();old='int main(int argc,char**v){try{'
if s.count(old)!=1:raise ValueError('expected one native CLI')
with tempfile.TemporaryDirectory() as tmp:
 p=Path(tmp);(p/'extracted.cpp').write_text(s.replace(old,'int pinned_command(int argc,char**v){try{'))
 subprocess.run(['c++','-std=c++17','-O2','-I'+tmp,'-I'+str(root/'sheets-eight'),*sys.argv[2:],str(here/'q_response.cpp'),'-lgmpxx','-lgmp','-o',str(p/'fixture')],check=True)
 subprocess.run([str(p/'fixture')],check=True)
