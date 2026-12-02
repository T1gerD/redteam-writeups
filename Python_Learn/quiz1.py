s = input("请输入文本:")
cnt = {}
for i in s:
    if (cnt.get(i)):
        cnt[i] += 1
    else:
        cnt[i] = 1
print(f"统计如下:")
print(cnt)