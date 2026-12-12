class Pet:
    print("pet class is running\n")
pet_object=Pet()
class PetProfile:
    catagory="pet"
    def __init__(self,name,animal_type,age,favorite_food):
        self.name=name
        self.animal_type=animal_type
        self.age=age
        self.favorite_food=favorite_food
pet1=PetProfile("amy","dog",7,"ground_beef")
pet2=PetProfile("ben","fish",1.5,"fish_flakes")
print("============STATS============")
print("Amy is a {}".format(pet1.catagory))
print("ben is a {}".format(pet2.catagory))
print("{} is a {} and is {} years old.".format(pet1.name,pet1.animal_type,pet1.age))
print("{} likes eating {}".format(pet1.name,pet1.favorite_food))
print("{} is a {} and is {} years old.".format(pet2.name,pet2.animal_type,pet2.age))
print("{} likes eating {}".format(pet2.name,pet2.favorite_food))
print("="*30)