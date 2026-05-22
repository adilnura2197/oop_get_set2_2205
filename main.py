class BankHisob:
    def __init__(self, ism, balans):
        self.ism = ism
        self.__balans = balans

    def get_balans(self):
        return self.__balans

    def set_balans(self, summa):
        if summa >= 0:
            self.__balans = summa
            print("Balans yangilandi")
        else:
            print("Noto'g'ri summa")


b1 = BankHisob("Ali", 1000)
print(b1.get_balans())
b1.set_balans(2000)
print(b1.get_balans())
