cnt = 0
with open("/home/t1ger/word.txt", "r", encoding="UTF-8") as f:
    for line in f:
        cnt += line.count("itheima")
print(cnt)