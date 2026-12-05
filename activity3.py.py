class Parrot:
    species="bird"
    def __init__(self,name,age):
        self.name=name
        self.age=age
blu=Parrot("blu",1)
woo=Parrot("woo",3)
print("the species of blu:",blu.species,"the species of woo:",woo.species)
print("blu's name:",blu.name)
print("blu's age:",blu.age)
print("woo's name:",woo.name)
print("woo's age:",woo.age)