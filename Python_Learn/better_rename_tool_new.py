import os
import sys
import re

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
            self.targets = [f for f in all_items if f.endswith(self.suffix)]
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
            print(f"🚀 开始在{self.folder_path}中执行重命名...")
            for target in self.targets:
                new_name = f"{self.prefix}_{self.cnt}{self.suffix}"
                old_path = os.path.join(self.folder_path, target)
                new_path = os.path.join(self.folder_path, new_name)
                if os.path.exists(new_name):
                    print(f"⚠️ 跳过：{new_name}已存在，防止覆盖原文件。")
                    self.cnt += 1
                    continue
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