import subprocess
p = subprocess.run(["ffmpeg", "-version"], capture_output=True)
print("rc:", p.returncode)
print("out:", p.stdout.decode(errors="replace")[:300])
print("err:", p.stderr.decode(errors="replace")[:300])