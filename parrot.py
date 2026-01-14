class Parrot:
    species = "bird"

    def __init__(self, name, age):
        self.name = name
        self.age = age

blu = Parrot("Blu", 10)
woo = Parrot("Woo", 15)
print(f"{blu.name} is a {blu.species} and is {blu.age} years old.")
print(f"{woo.name} is also a {woo.species} and is {woo.age} years old.")
