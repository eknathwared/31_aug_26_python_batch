# class Animal:
#     def sound(self):
#         print("Some generic animal sound")
        
# class Dog(Animal):
#     def sound(self):
#         print("Woof!")
# class Cat(Animal):
#     def sound(self):
#         print("Meow!")  
# class Cow(Animal):
#     def sound(self):
#         print("Moo!")


class Bank:
    def bank_name(self):
        print("This is a Bank")

class SBI(Bank):
    def bank_name(self):
        print("State Bank of India")

class HDFC(Bank):
    def bank_name(self):
        print("HDFC Bank")

class ICICI(Bank):
    def bank_name(self):
        print("ICICI Bank")

s1 = SBI()
h1 = HDFC()
i1 = ICICI()

s1.bank_name()
h1.bank_name()
i1.bank_name()