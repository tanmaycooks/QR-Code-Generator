import os
import random
import subprocess
from datetime import datetime, timedelta

def random_date_2025():
    start = datetime(2025, 1, 1)
    end = datetime(2025, 12, 31)
    delta = end - start
    random_days = random.randrange(delta.days)
    return start + timedelta(days=random_days)

date_2025 = random_date_2025().isoformat()
print(f"Selected random date: {date_2025}")

commands = [
    ["git", "init"],
    ["git", "add", "."],
]

# Set environment variables for the commit command specifically
env = os.environ.copy()
env["GIT_AUTHOR_DATE"] = date_2025
env["GIT_COMMITTER_DATE"] = date_2025

try:
    for cmd in commands:
        subprocess.run(cmd, check=True)
    
    # Commit with the specific date environment
    subprocess.run(["git", "commit", "-m", "Initial commit"], check=True, env=env)
    
    # Branch and remote
    subprocess.run(["git", "branch", "-M", "main"], check=True)
    subprocess.run(["git", "remote", "add", "origin", "https://github.com/tanmaycooks/QR-Code-Generator.git"], check=True)
    
    print("Repository initialized and backdated commit created successfully.")

except subprocess.CalledProcessError as e:
    print(f"Error executing git command: {e}")
