import os

def encode(line):
    out = []
    run = 1
    for i in range(1, len(line) + 1):
        if i < len(line) and line[i] == line[i - 1]:
            run += 1
        else:
            out.append(f"{line[i - 1]}{run}")
            run = 1
    return "".join(out)

with open("/input/run-length.in") as f:
    lines = f.read().splitlines()
os.makedirs("/output", exist_ok=True)
with open("/output/run-length.out", "w") as f:
    f.write("\n".join(encode(x) for x in lines))
    if lines:
        f.write("\n")
