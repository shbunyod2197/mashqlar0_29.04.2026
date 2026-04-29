# 1
class Inson:
    def __init__(self, ism, yoshi):
        self.ism = ism
        self.yoshi = yoshi

    def malumot(self):
        print(self.ism)
        print(self.yoshi)

class Talaba(Inson):
    def __init__(self, ism, yoshi, universitet):
        super().__init__(ism, yoshi)
        self.universitet = universitet

    def malumot(self):
        super().malumot()
        print(self.universitet)

t = Talaba("ali", 20, "TaTu")
t.malumot()

# 2
class Hayvon:
    def __init__(self, nomi):
        self.nomi = nomi

    def ovoz(self):
        print("Nomalum ovoz")

class IT(Hayvon):
    def __init__(self, nomi, zoti):
        super().__init__(nomi)
        self.zoti = zoti

    def ovoz(self):
        print("VOV")

o1 = IT("Bobik", "it")
o1.ovoz()

# 3
class Transport:
    def __init__(self, nomi, tezlik):
        self.nomi = nomi
        self.tezlik = tezlik

    def info(self):
        print(self.nomi, self.tezlik)


class Mashina(Transport):
    def __init__(self, nomi, tezlik, yoqilgi):
        super().__init__(nomi, tezlik)
        self.yoqilgi = yoqilgi

    def info(self):
        super().info()
        print(self.yoqilgi)


a = Mashina('coblt', 4, "30")
a.info()

# 4
class Xodim:
    def __init__(self, ism, maosh):
        self.ism = ism
        self.maosh = maosh

    def info(self):
        print(self.ism)
        print(self.maosh)


class Dasturchi(Xodim):
    def __init__(self, ism, maosh, til):
        super().__init__(ism, maosh)
        self.til = til

    def info(self):
        super().info()
        print(self.til)

a = Dasturchi("Bunyod", 7777, "uzbek")
a.info()

# 5
class Telefon:
    def __init__(self, model):
        self.model = model

    def info(self):
        print(self.model)


class Smartfon(Telefon):
    def __init__(self, model, xotira):
        super().__init__(model)
        self.xotira = xotira

    def info(self):
        super().info()
        print(self.xotira)

a = Smartfon("Ipho=nr", 256)
a.info()

# 6
class Shaxs:
    def __init__(self, ism):
        self.ism = ism

    def salom(self):
        print(f"salom: {self.ism}")

class Oqtuvchi(Shaxs):
    def __init__(self, ism, fan):
        super().__init__(ism)
        self.fan = fan

    def salom(self):
        super().salom()
        print(f"salom: {self.ism}")


a = Oqtuvchi("aa", "da")
a.salom()

# 7
class Kitob:
    def __init__(self, nomi):
        self.nomi = nomi

    def info(self):
        print(self.nomi)

class Darslik(Kitob):
    def __init__(self, nomi, fan):
        super().__init__(nomi)
        self.fan = fan

    def info(self):
        super().info()
        print(self.fan)


d = Darslik("Algebra", "Matematika")
d.info()

# 8
class Avto:
    def __init__(self, nomi):
        self.nomi = nomi

    def yurish(self):
        print(self.nomi)

class ElektroAvto(Avto):
    def __init__(self, nomi, quvvat):
        super().__init__(nomi)
        self.quvvat = quvvat

    def yurish(self):
        super().yurish()
        print(self.quvvat)

e = ElektroAvto("Tesla", "100kW")
e.yurish()

# 9
class Kompyuter:
    def __init__(self, cpu):
        self.cpu = cpu

    def info(self):
        print(self.cpu)

class Noutbuk(Kompyuter):
    def __init__(self, cpu, batareya):
        super().__init__(cpu)
        self.batareya = batareya

    def info(self):
        super().info()
        print(self.batareya)

n = Noutbuk("i7", "5 soat")
n.info()

# 10
class Oyinchi:
    def __init__(self, ism):
        self.ism = ism

    def info(self):
        print(self.ism)

class ProOyinchi(Oyinchi):
    def __init__(self, ism, reyting):
        super().__init__(ism)
        self.reyting = reyting

    def info(self):
        super().info()
        print(self.reyting)

p = ProOyinchi("Ali", 2500)
p.info()
