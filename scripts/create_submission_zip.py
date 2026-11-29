import os
import zipfile
import shutil
import time

repo_dir = r"C:\Users\jehan\Downloads\SQE-FinalProject-Pretalx"
downloads_dir = r"C:\Users\jehan\Downloads"

names = [
    "Project_24I-3143_24I-3055_24I-3186_C.zip",
    "Project_24i-3143_24i-3055_24i-3186_C.zip",
    "Project_24I-3143_24I-3055_24I-3186_SectionC.zip"
]

target_zip = os.path.join(downloads_dir, names[0])
exclude_dirs = {".venv", "__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache", "dist", "build"}
exclude_extensions = {".pyc", ".pyo"}

print(f"Creating submission zip at {target_zip}...")
start_time = time.time()

total_files = 0
with zipfile.ZipFile(target_zip, 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as zipf:
    for root, dirs, files in os.walk(repo_dir):
        dirs[:] = [d for d in dirs if d not in exclude_dirs]
        for file in files:
            _, ext = os.path.splitext(file)
            if ext in exclude_extensions:
                continue
            full_path = os.path.join(root, file)
            rel_path = os.path.relpath(full_path, repo_dir)
            zipf.write(full_path, rel_path)
            total_files += 1

# Copy to convenient aliases
for alt_name in names[1:]:
    alt_path = os.path.join(downloads_dir, alt_name)
    if target_zip.lower() != alt_path.lower():
        shutil.copyfile(target_zip, alt_path)

elapsed = time.time() - start_time
size_mb = os.path.getsize(target_zip) / (1024 * 1024)
print(f"Done! Added {total_files} files in {elapsed:.1f}s.")
print(f"Created: {target_zip} ({size_mb:.2f} MB)")
for alt_name in names[1:]:
    print(f"Created alias: {os.path.join(downloads_dir, alt_name)}")
