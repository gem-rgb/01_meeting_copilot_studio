"""
Zip the repository for Silver platform submission.
Uses -Force equivalent to include hidden .git directory.
Matches the proven approach from AI_RealTime_Translator and 02_support_triage_mesh.
"""
import os
import zipfile
import subprocess
import sys


def create_submission_zip(source_dir, output_path, top_level_name, excludes):
    """Create a ZIP with proper .git inclusion, matching the working project structure."""
    if os.path.exists(output_path):
        os.remove(output_path)

    with zipfile.ZipFile(output_path, 'w', zipfile.ZIP_DEFLATED) as zf:
        for root, dirs, files in os.walk(source_dir):
            # Skip excluded directories (mutate in-place)
            dirs[:] = [d for d in dirs if d not in excludes]

            for d in dirs:
                dir_full = os.path.join(root, d)
                rel = os.path.relpath(dir_full, source_dir)
                arc = f"{top_level_name}/{rel}".replace("\\", "/") + "/"
                zi = zipfile.ZipInfo(arc)
                zi.external_attr = 0o40755 << 16
                zf.writestr(zi, "")

            for f in files:
                fp = os.path.join(root, f)
                # Skip the output zip itself
                if os.path.abspath(fp) == os.path.abspath(output_path):
                    continue
                rel = os.path.relpath(fp, source_dir)
                arc = f"{top_level_name}/{rel}".replace("\\", "/")

                # Fix timestamps < 1980
                try:
                    st = os.stat(fp)
                    if st.st_mtime < 315532800:
                        os.utime(fp, (315532800, 315532800))
                except Exception:
                    pass

                zf.write(fp, arc)

    size_mb = os.path.getsize(output_path) / (1024 * 1024)
    print(f"Created {output_path}  ({size_mb:.1f} MB)")


def create_task_zip(task_dir, output_path):
    """Zip the my-task directory contents at the root of the archive."""
    if os.path.exists(output_path):
        os.remove(output_path)

    with zipfile.ZipFile(output_path, 'w', zipfile.ZIP_DEFLATED) as zf:
        for root, dirs, files in os.walk(task_dir):
            for f in files:
                fp = os.path.join(root, f)
                rel = os.path.relpath(fp, task_dir)
                arc = rel.replace("\\", "/")
                zf.write(fp, arc)

    size_kb = os.path.getsize(output_path) / 1024
    print(f"Created {output_path}  ({size_kb:.1f} KB)")


def main():
    base = r"c:\Users\HomePC\Desktop\01_meeting_copilot_studio"
    top_name = "meeting_copilot_studio"

    # Ensure .git is NOT hidden (Windows marks it hidden by default)
    git_dir = os.path.join(base, ".git")
    if os.path.isdir(git_dir):
        subprocess.run(["attrib", "-h", git_dir], check=False)
        print(f".git hidden attribute removed")

    # Verify git health
    r = subprocess.run(["git", "fsck"], cwd=base, capture_output=True, text=True)
    if r.returncode != 0:
        print(f"WARNING: git fsck failed:\n{r.stderr}")
    else:
        print("git fsck: OK")

    r = subprocess.run(
        ["git", "log", "--oneline"],
        cwd=base, capture_output=True, text=True,
    )
    commit_count = len(r.stdout.strip().splitlines())
    print(f"Commit count: {commit_count}")

    # Directories to skip when zipping the repo
    excludes = {"node_modules", "dist", "my-task", "target",
                "test_unzip", "test_zip_dir", "__pycache__", ".mypy_cache"}

    repo_zip = r"c:\Users\HomePC\Desktop\01_meeting_copilot_studio_Submission.zip"
    create_submission_zip(base, repo_zip, top_name, excludes)

    # Verify .git/HEAD is in the archive
    with zipfile.ZipFile(repo_zip, 'r') as zf:
        names = zf.namelist()
        head_path = f"{top_name}/.git/HEAD"
        if head_path in names:
            print(f"Verified: {head_path} present in archive")
        else:
            print(f"ERROR: {head_path} NOT found in archive!")
            sys.exit(1)

        git_entries = [n for n in names if "/.git/" in n or n.endswith("/.git/")]
        print(f".git entries in archive: {len(git_entries)}")

    # Task zip
    task_dir = os.path.join(base, "my-task")
    task_zip = r"c:\Users\HomePC\Desktop\private_meeting_copilot_task.zip"
    create_task_zip(task_dir, task_zip)

    print("\nDone! Ready for Silver upload.")


if __name__ == "__main__":
    main()
