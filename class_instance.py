class cuckoo :
    species = "bird"
    def __init__(self,name,age) :
        self.name = name
        self.age = age
blu = cuckoo('Blu',15)
parrot = cuckoo('Parrot',10)
print('Blu is a',blu.species)
print("Parrot is a",parrot.species)
print(blu.name,'is',blu.age,'years old')
print(parrot.name,'is',parrot.age,'years old')