def printf_file_info(file_name):
    try:
        f = open(file_name, "r")
        print(f.read())
    except Exception as e:
        print(f"程序异常了，原因是：{e}")
    finally:
        if f:
            f.close()

def append_to_file(file_name, data):
    f = open(file_name, "a")
    f.write(data)

