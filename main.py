from pathlib import Path
line = "Deploying on Friday is letting your code plan your weekend: a 3 a.m. rollback, in pajamas."
Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(line + "\n")
print(line)
