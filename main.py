import os

# Revised: sting lands on me, not the machine.
line = "My AI coworker did my whole report overnight, then asked why I was the one who looked tired."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
print(line)
