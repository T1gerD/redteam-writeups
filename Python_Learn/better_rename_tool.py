import os
import sys
import re

def rename(folder_path, prefix, suffix):
    if not os.path.isdir(folder_path):
        print(f"❌错误：找不到目录'{folder_path}'，请检查路径是否正确。")
        return
    else:
        all_items = os.listdir(folder_path)
        targets = [f for f in all_items if f.endswith(f".{suffix}")]
        if not targets:
            print(f"⚠️ 提示：在目录'{folder_path}'中未找到.{suffix}文件。")
            return
        else:
            targets.sort(key=lambda x:
            int(re.search(r'\d+', x).group()) if re.search(r'\d+', x) else 0)
            cnt = 1
            for target in targets:
                new_name = f"{prefix}_{cnt}.{suffix}"
                old_path = os.path.join(folder_path,target)
                new_path = os.path.join(folder_path, new_name)

                os.rename(old_path,new_path)
                print(f"✅ 成功：{target} ---> {new_name}")
                cnt += 1
        print(f"\n🎉 任务完成！共重命名了{cnt-1}个文件。")

if __name__ == "__main__":
    if len (sys.argv) != 4:
        print("💡 用法提示：")
        print("python3 better_rename_tool.py <文件夹路径> <你想加的前缀> <你想修改的文件的后缀（不用加点）>")
        print("例如：python3 better_rename_tool.py /home/test myprefix mysuffix")

    else:
        target_path = sys.argv[1]
        excepted_prefix = sys.argv[2]
        target_suffix = sys.argv[3]
        rename(target_path,excepted_prefix,target_suffix)
