# ==============================
# Singleton Pattern
# ==============================
class PetStore:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.store_name = "Ultimate Pet Store"
            cls._instance.inventory = []
        return cls._instance

    def add_item(self, item):
        self.inventory.append(item)

    def display_inventory(self):
        print(f"\n=== {self.store_name} Inventory ===")
        for item in self.inventory:
            print(item.get_details())
        print("===================================")


# ==============================
# Factory Method Pattern
# ==============================
class Animal:
    def get_details(self):
        pass


class Dog(Animal):
    def __init__(self, name, breed, price):
        self.name = name
        self.breed = breed
        self.price = price

    def get_details(self):
        return f"Dog | Name: {self.name}, Breed: {self.breed}, Price: ${self.price}"


class Cat(Animal):
    def __init__(self, name, color, price):
        self.name = name
        self.color = color
        self.price = price

    def get_details(self):
        return f"Cat | Name: {self.name}, Color: {self.color}, Price: ${self.price}"


class AnimalFactory:
    def create(self):
        pass


class DogFactory(AnimalFactory):
    def __init__(self, name, breed, price):
        self.name = name
        self.breed = breed
        self.price = price

    def create(self):
        return Dog(self.name, self.breed, self.price)


class CatFactory(AnimalFactory):
    def __init__(self, name, color, price):
        self.name = name
        self.color = color
        self.price = price

    def create(self):
        return Cat(self.name, self.color, self.price)


# ==============================
# Prototype Pattern
# ==============================
class Accessory:
    def clone(self):
        pass


class Collar(Accessory):
    def __init__(self, color, size, price):
        self.color = color
        self.size = size
        self.price = price

    def clone(self):
        return Collar(self.color, self.size, self.price)

    def get_details(self):
        return f"Collar | Color: {self.color}, Size: {self.size}, Price: ${self.price}"


# ==============================
# Main Execution
# ==============================
if __name__ == "__main__":

    # Singleton test
    store1 = PetStore()
    store2 = PetStore()

    print("Singleton Test:")
    print("Same instance:", store1 is store2)

    # Factory usage
    dog = DogFactory("Buddy", "Golden Retriever", 500).create()
    cat = CatFactory("Luna", "Black", 300).create()

    store1.add_item(dog)
    store1.add_item(cat)

    # Prototype usage
    base_collar = Collar("Red", "M", 15.99)
    collar_1 = base_collar.clone()
    collar_2 = base_collar.clone()

    collar_2.color = "Blue"

    store1.add_item(collar_1)
    store1.add_item(collar_2)

    # Output
    store1.display_inventory()