import os

line = "Deploying on Friday is just scheduling your incident for the exact moment everyone with the rollback password goes offline."

try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
except Exception:
    pass

print(line)
