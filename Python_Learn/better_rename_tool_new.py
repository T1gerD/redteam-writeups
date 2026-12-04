import os
import sys
import re
#
# def rename(folder_path, prefix, suffix):
#     if not os.path.isdir(folder_path):
#         print(f"❌错误：找不到目录'{folder_path}'，请检查路径是否正确。")
#         return
#     else:
#         all_items = os.listdir(folder_path)
#         targets = [f for f in all_items if f.endswith(f".{suffix}")]
#         if not targets:
#             print(f"⚠️ 提示：在目录'{folder_path}'中未找到.{suffix}文件。")
#             return
#         else:
#             targets.sort(key=lambda x:
#             int(re.search(r'\d+', x).group()) if re.search(r'\d+', x) else 0)
#             cnt = 1
#             for target in targets:
#                 new_name = f"{prefix}_{cnt}.{suffix}"
#                 old_path = os.path.join(folder_path,target)
#                 new_path = os.path.join(folder_path, new_name)
#
#                 os.rename(old_path,new_path)
#                 print(f"✅ 成功：{target} ---> {new_name}")
#                 cnt += 1
#         print(f"\n🎉 任务完成！共重命名了{cnt-1}个文件。")
#
# if __name__ == "__main__":
#     if len (sys.argv) != 4:
#         print("💡 用法提示：")
#         print("python3 better_rename_tool.py <文件夹路径> <你想加的前缀> <你想修改的文件的后缀（不用加点）>")
#         print("例如：python3 better_rename_tool.py /home/test myprefix mysuffix")
#
#     else:
#         target_path = sys.argv[1]
#         excepted_prefix = sys.argv[2]
#         target_suffix = sys.argv[3]
#         rename(target_path,excepted_prefix,target_suffix)


class Renamer:
    def __init__(self,folder_path, suffix, prefix):
        self.folder_path = folder_path
        self.suffix = suffix
        self.prefix = prefix
        self.cnt = 1
        self.targets = []

    def scan_file(self):
        if not os.path.isdir(self.folder_path):
            print("该路径不存在，请输入正确文件夹路径")
            return False
        else:
            all_items = os.listdir(self.folder_path)
            self.targets = [f for f in all_items if f.endswith(f"{self.suffix}")]
            self.targets.sort(key=lambda x:
                int(re.search(r'\d+', x).group()) if re.search(r'\d+', x) else 0)
            if self.targets:
                print(f"已找到{self.folder_path}路径下所有{self.suffix}文件")
                return True
            else:
                print(f"⚠️ 未在{self.folder_path}路径下找到{self.suffix}文件")
                return False

    def rename(self):
        if self.scan_file():
            for target in self.targets:
                new_name = f"{self.prefix}_{self.cnt}{self.suffix}"
                old_path = os.path.join(self.folder_path, target)
                new_path = os.path.join(self.folder_path, new_name)
                os.rename(old_path, new_path)
                print(f"✅ 成功：{target} ---> {new_name}")
                self.cnt += 1
            return True

        else:
            print("请重试")
            return False

if __name__ == '__main__':
    if len(sys.argv) != 4:
        print("💡 用法提示：")
        print("python3 better_rename_tool_new.py <文件夹路径> <你想修改的文件的后缀> <你想添加的文件名前缀>")
        print("例如：python3 better_rename_tool.py /home/test mysuffix myprefix")

    else:
        mission = Renamer(sys.argv[1], sys.argv[2], sys.argv[3])
        if mission.rename():
            print(f"\n🎉 任务完成！共重命名了{mission.cnt-1}个文件。")