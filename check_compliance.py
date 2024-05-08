import zipfile
import os

z = zipfile.ZipFile(r'C:\Users\HomePC\Desktop\01_meeting_copilot_studio_Submission.zip')
names = z.namelist()
top_dirs = set(n.split('/')[0] for n in names if '/' in n)
print(f'Top-level dirs: {top_dirs}')
has_head = any(n.endswith('.git/HEAD') for n in names)
print(f'Has .git/HEAD: {has_head}')
print(f'Total entries: {len(names)}')
git_entries = [n for n in names if '/.git/' in n or n.endswith('/.git/')]
print(f'.git entries: {len(git_entries)}')
print('First 5 entries:')
for n in names[:5]:
    print(f'  {n}')
print()
# Phase 5: Check my-task directory
task_dir = r'c:\Users\HomePC\Desktop\01_meeting_copilot_studio\my-task'
print('=== Phase 5: my-task contents ===')
for root, dirs, files in os.walk(task_dir):
    for f in files:
        fp = os.path.join(root, f)
        rel = os.path.relpath(fp, task_dir)
        size = os.path.getsize(fp)
        print(f'  {rel} ({size} bytes)')
