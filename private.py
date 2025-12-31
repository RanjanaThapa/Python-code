class account:
    def __init__(self, acc_no, acc_pass):
        self.__acc_no = acc_no
        self.__acc_pass = acc_pass

    def restart(self):
        print(self.__acc_no)

    def get_acc_no(self):
        return self.__acc_no

s1 = account("1234", "ranjana")
print(s1.get_acc_no())