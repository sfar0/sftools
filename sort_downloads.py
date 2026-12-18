from pathlib import Path
import shutil
import os

# target folder to be cleaned
p = "/home/omega/Downloads"

def create_dir(path):
    path_full = os.path.join(p, path)
    if Path(path_full).exists():
        print("Folder exists")
    else:
        print("Folder doesn't exist")
        try:
            os.mkdir(path_full)
            print(f"Directory '{path_full}' created successfully.")
        except FileExistsError:
            print(f"Directory '{path_full}' already exists.")
        except PermissionError:
            print(f"Permission denied: Unable to create '{path_full}'.")
        except Exception as e:
            print(f"An error occurred: {e}")
    return path_full

def copy_file(source, output):
    p_o = Path(output)
    if p_o.exists():
        p_o_stm = p_o.stat().st_mtime
        p_e_stm = Path(source).stat().st_mtime
        if (p_o_stm > p_e_stm):
            print(source ," should be del \n")
            os.remove(source)
        else:
            print(source ," should be moved \n")
            os.remove(output)
            shutil.move(source, output)
    else:
         shutil.move(source, output)
         print("File copied")

def main():
    is_seen = {}
    nb_file_per_dir = {}
    fp = Path(p)
    fs = [x for x in fp.iterdir() if not x.is_dir()]

    for f in fs:
        file_path = str(f)
        extension_index = file_path.rfind(".")
        slash_index = file_path.rfind('/')
        file_name = file_path[slash_index + 1:]

        if extension_index == -1:
            key = "others"
        else:
            key = file_path[extension_index + 1:]

        if key not in is_seen:
            target_dir = create_dir(key)
            is_seen[key] = target_dir
            nb_file_per_dir[key] = 1
        else:
            target_dir = is_seen[key]
            nb_file_per_dir[key] += 1

        copy_output = os.path.join(target_dir, file_name)
        copy_file(file_path, copy_output)

    print(nb_file_per_dir)

if __name__ == "__main__":
    main()
