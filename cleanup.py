import os, shutil, datetime

def organize_files(folder):
    log_file = "cleanup_log.txt"
    with open(log_file, "a") as log:
        log.write(f"\n=== Cleanup run: {datetime.datetime.now()} ===\n")

        for filename in os.listdir(folder):
            src = os.path.join(folder, filename)
            if os.path.isfile(src):
                ext = filename.split('.')[-1].lower()
                dest_dir = os.path.join(folder, ext + "_files")
                os.makedirs(dest_dir, exist_ok=True)
                shutil.move(src, os.path.join(dest_dir, filename))
                log.write(f"Moved {filename} → {dest_dir}\n")

if __name__ == "__main__":
    organize_files("sample_files")
    print("✅ Cleanup complete!")
