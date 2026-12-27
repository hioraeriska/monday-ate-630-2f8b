import os
os.makedirs("/output", exist_ok=True)
# revision: client reassigned too, status loss escalates
line = "Monday ate my 6:30 alarm; by 9:04 Dana had run standup, reassigned my client, and taught the intern my parking spot."
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(line)
print(len(line))
