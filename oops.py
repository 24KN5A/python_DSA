# class A:
#     def __init__(self,name,age,gender):
#         self.__name=name
#         self._age=age
#         self.gender=gender
# a1=A("dinesh",21,"male")
# a2=A("madem",21,"female")
# print(a1.__name)
# print(a2._age)
# print(a2.gender)

from abc import ABC,abstractmethod
class bankAccount(ABC):
    def __iit__(self,balance):
        self.__balance=balance
    def deposit(self,amount):
        self.__balance+=amount
    def withdraw(self,amount):
        self.__blance-=amount
    def getbalance(self):
        return self.__balance
    @abstractmethod
    def iterestcale(self):
        pass