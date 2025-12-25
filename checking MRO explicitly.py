class Alpha:
    pass
class Beta(Alpha):
    pass
class Gamma(Beta):
    pass
print(Gamma.mro())
