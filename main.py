import os, re

RUN = re.compile(r"(.)\1*")

def encode(line):
    return "".join(f"{m.group(1)}{len(m.group(0))}" for m in RUN.finditer(line))

with open("/input/run-length.in") as f:
    lines = f.read().splitlines()
os.makedirs("/output", exist_ok=True)
with open("/output/run-length.out", "w") as f:
    f.write("\n".join(encode(x) for x in lines))
    if lines:
        f.write("\n")
