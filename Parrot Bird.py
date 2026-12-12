class Parrot:
    species ="bird"
    def __init__(self,name,age):
        self.name= name
        self.age= age
Blu = Parrot("Blu",10)
Woo = Parrot("Woo",15)
print("Blu is a {}".format(Blu.species))
print("Woo is also a {}".format(Woo.species))
print(Blu.name, "is", Blu.age,"years old")
print(Woo.name, "is", Woo.age,"years old")