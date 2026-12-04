class Phone:
    def __init__(self, yon):
        self.__is_5g_enable = yon

    def __check_5g(self):
        if self.__is_5g_enable:
            print("5g开启")
        else:
            print("5g关闭，使用4g网络")
    def call_bay_5g(self):
        self.__check_5g()
        print("正在通话中")

p1 = Phone(True)
p2 = Phone(False)

p1.call_bay_5g()
p2.call_bay_5g()