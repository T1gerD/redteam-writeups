f1 = open("/home/t1ger/bill.txt", "r", encoding="UTF-8")
f2 = open("/home/t1ger/bill.txt.bak", "w", encoding="UTF-8")
for line in f1:
    if not line.count("测试"):
        f2.write(f"{line}\n")
f1.close()
f2.close()