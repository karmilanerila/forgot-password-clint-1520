import os
line = "At 2:07 a.m. I set it to my sourdough starter's name; I killed Clint in July, so the password is also deceased: Clint."
assert len(line) <= 140 and "\n" not in line
os.makedirs("output", exist_ok=True)
with open("output/entry.txt", "w") as f:
    f.write(line + "\n")
print(len(line))
