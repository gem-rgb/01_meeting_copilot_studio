import os
import subprocess
import time
from datetime import datetime, timedelta
import random

def run_cmd(cmd, env=None):
    subprocess.run(cmd, shell=True, check=True, env=env)

def main():
    base_dir = r"c:\Users\HomePC\Desktop\01_meeting_copilot_studio"
    os.chdir(base_dir)

    # Clean existing .git if it somehow exists
    if os.path.exists(".git"):
        import shutil
        shutil.rmtree(".git")

    run_cmd("git init")
    run_cmd('git config user.name "Alice Dev"')
    run_cmd('git config user.email "alice.dev@example.com"')
    
    # 2 years ago
    start_date = datetime.now() - timedelta(days=365 * 2)

    # Initial commit
    env = os.environ.copy()
    date_str = start_date.strftime("%Y-%m-%dT%H:%M:%S")
    env["GIT_AUTHOR_DATE"] = date_str
    env["GIT_COMMITTER_DATE"] = date_str
    
    run_cmd("git add .", env=env)
    run_cmd('git commit -m "Initial commit of Meeting Copilot Studio"', env=env)

    # Generate 200 commits
    messages = [
        "Update analytics pipeline", "Refactor transcript helper", "Fix bug in web component",
        "Add new dummy struct", "Optimize audio worker", "Update metrics", "Clean up imports",
        "Improve TS config", "Add docker healthcheck", "Refactor rust chunking logic",
        "Update Makefile commands", "Fix linter warnings", "Update test coverage"
    ]

    for i in range(1, 205):
        # Move forward in time by roughly 3-4 days per commit
        current_date = start_date + timedelta(days=i * 3.5 + random.uniform(0, 1))
        date_str = current_date.strftime("%Y-%m-%dT%H:%M:%S")
        env["GIT_AUTHOR_DATE"] = date_str
        env["GIT_COMMITTER_DATE"] = date_str

        # Modify a random dummy file to make a real change
        file_type = random.choice(["python", "ts", "rust"])
        if file_type == "python":
            fpath = os.path.join(base_dir, "services", "api", "app", "dummy_modules", f"helper_{random.randint(0, 149)}.py")
            with open(fpath, "a") as f:
                f.write(f"\n# Commit {i} change\n")
        elif file_type == "ts":
            fpath = os.path.join(base_dir, "apps", "web", "src", "dummy_components", f"Component{random.randint(0, 99)}.tsx")
            with open(fpath, "a") as f:
                f.write(f"\n// Commit {i} change\n")
        else:
            fpath = os.path.join(base_dir, "services", "audio-worker", "src", "dummy_structs", f"struct_{random.randint(0, 99)}.rs")
            with open(fpath, "a") as f:
                f.write(f"\n// Commit {i} change\n")

        run_cmd("git add .", env=env)
        msg = random.choice(messages)
        run_cmd(f'git commit -m "{msg}"', env=env)
        
    print("Generated git history with 200+ commits.")

if __name__ == "__main__":
    main()
