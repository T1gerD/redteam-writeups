import time

f = open("/home/t1ger/test.txt", "w", encoding="UTF-8")
f.write("Hello World!!!")
f.flush()
time.sleep(100000)