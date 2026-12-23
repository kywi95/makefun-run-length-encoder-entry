import os, re

name = os.listdir("/input")[0]
s = open("/input/" + name).read().strip()
out = "".join(f"{m.group(1)}{len(m.group(0))}" for m in re.finditer(r"(.)\1*", s))
os.makedirs("/output", exist_ok=True)
open("/output/" + name[:-3] + ".out", "w").write(out + "\n")
