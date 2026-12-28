import subprocess,os,glob,shutil
subprocess.run('git checkout -q origin/main -- .',shell=True)
r=subprocess.run('ONESTOP1228_SHOTS=/tmp/bs timeout 200 python3 -I -B tour-src/tests/test_onestop1228_ui.py 2>&1 | tail -60',shell=True,capture_output=True,text=True)
print('### base ui');print(r.stdout.replace('NG','BNG'))
os.makedirs('/tmp/shots',exist_ok=True)
for f in glob.glob('/tmp/bs/*.jpg'): shutil.copy(f,'/tmp/shots/base-'+os.path.basename(f))
