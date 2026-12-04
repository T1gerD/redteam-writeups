class Phone:
    __current_voltage = 1

    def __keep_single_corn(self):
        print("让CPU以单核模式运行")
    def call_by_5g(self):
        if self.__current_voltage >= 1:
            print("5G通话已开启")
        else:
            self.__keep_single_corn()

phone = Phone()
phone.call_by_5g()