#assignment 1

# Base class
class Smartphone:
    def __init__(self, brand, model, battery):
        self.brand = brand
        self.model = model
        self.battery = battery  # battery percentage

    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}... 📞")

    def charge(self, amount):
        self.battery = min(100, self.battery + amount)
        print(f"{self.brand} {self.model} charged to {self.battery}% 🔋")

    def __str__(self):
        return f"{self.brand} {self.model} ({self.battery}% battery)"


# Derived class (Inheritance)
class GamingPhone(Smartphone):
    def __init__(self, brand, model, battery, cooling_system):
        super().__init__(brand, model, battery)
        self.cooling_system = cooling_system

    def play_game(self, game):
        if self.battery > 10:
            self.battery -= 10
            print(f"Playing {game} on {self.brand} {self.model}! (Battery: {self.battery}%)")
        else:
            print(f"Not enough battery to play {game}")

    # Polymorphism: overriding __str__ to show extra info
    def __str__(self):
        return f"{self.brand} {self.model} - Gaming Edition ({self.battery}% battery, Cooling: {self.cooling_system})"


# Example usage
phone1 = Smartphone("Samsung", "Galaxy S24", 50)
phone2 = GamingPhone("Asus", "ROG Phone 7", 80, "Liquid Cooling")

print(phone1)
phone1.call("123-456-789")
phone1.charge(30)

print(phone2)
phone2.play_game("Call of Duty Mobile")


#Polymorphism Challenge

class Vehicle:
    def move(self):
        pass  # Abstract placeholder (will be overridden)


class Car(Vehicle):
    def move(self):
        print("Driving")


class Plane(Vehicle):
    def move(self):
        print("Flying")


class Boat(Vehicle):
    def move(self):
        print("Sailing")


# Demonstration of polymorphism
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()
class Vehicle:
    def move(self):
        pass  # Abstract placeholder (will be overridden)


class Car(Vehicle):
    def move(self):
        print("Driving")


class Plane(Vehicle):
    def move(self):
        print("Flying")


class Boat(Vehicle):
    def move(self):
        print("Sailing")


# Demonstration of polymorphism
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()
