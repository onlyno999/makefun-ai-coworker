import os

# Revised: land the sting on the human, not the machine.
line = "My AI coworker did my whole report overnight, then politely asked why I still looked tired."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
print(line)
