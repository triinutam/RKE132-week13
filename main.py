from animal import Animal, Cat, Dog

neighbours_cat = Cat("Alissa")

my_cat = Cat("Musti")

""" for i in range(2):
    my_cat.sleep() """

my_dog = Dog("Rio")
""" my_dog.bark() """

neighbours_dog = Dog("Brita")

my_cat.cat_sees(neighbours_dog)