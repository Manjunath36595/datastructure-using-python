class Alpha:
    def fun1(self):
        print("I am Alpha")
class Beta(Alpha):
    def fun2(self):
        print("I am Beta")
class Gamma(Beta):
    pass
g = Gamma()
print(dir(Gamma))
