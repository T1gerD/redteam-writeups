import os
folder = "/home/t1ger/rename_test"
prefix = "新"
targets = os.listdir(folder)
targets.sort()
cnt = 1
for target in targets:
    if target.endswith(".txt"):
        old_path = os.path.join(folder,target)
        new_name = f"{prefix}_{cnt}.txt"
        new_path = os.path.join(folder,new_name)
        os.rename(old_path,new_path)
        print(f"改名成功:{target} -> {new_name}")
        cnt += 1
