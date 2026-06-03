import os
import shutil


def copy_dir_recursive(src, dst):
# Delete destination if it exists
    if os.path.exists(dst):
        print(f"Deleting existing directory: {dst}")
        shutil.rmtree(dst)

# Recreate destination directory
    print(f"Creating directory: {dst}")
    os.mkdir(dst)

# Loop through source contents
    for item in os.listdir(src):
        src_path = os.path.join(src, item)
        dst_path = os.path.join(dst, item)

# If it's a file → copy it
        if os.path.isfile(src_path):
            print(f"Copying file: {src_path} -> {dst_path}")
            shutil.copy(src_path, dst_path)

# If it's a directory → recurse
        else:
            print(f"Entering directory: {src_path}")
            copy_dir_recursive(src_path, dst_path)
