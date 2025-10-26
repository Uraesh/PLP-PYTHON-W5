# 🎯 Assignment 1: Création d'une classe avec héritage et encapsulation

class Superhero:
    def __init__(self, name, power, origin):
        self.name = name
        self.power = power
        self.origin = origin

    def introduce(self):
        print(f"🦸‍♂️ Je suis {self.name}, mon pouvoir est {self.power} et je viens de {self.origin}.")

    def use_power(self):
        print(f"{self.name} utilise son pouvoir : {self.power}!")

# Classe dérivée avec encapsulation
class FlyingHero(Superhero):
    def __init__(self, name, power, origin, altitude):
        super().__init__(name, power, origin)
        self.__altitude = altitude  # attribut privé

    def fly(self):
        print(f"{self.name} vole à {self.__altitude} mètres d'altitude.")

    def get_altitude(self):
        return self.__altitude


# 🎭 Activity 2: Polymorphisme avec méthode move()

class Vehicle:
    def move(self):
        print("Ce véhicule se déplace.")

class Car(Vehicle):
    def move(self):
        print("🚗 La voiture roule sur la route.")

class Plane(Vehicle):
    def move(self):
        print("✈️ L'avion vole dans le ciel.")

class Boat(Vehicle):
    def move(self):
        print("🚢 Le bateau navigue sur l'eau.")


# ✅ Exécution des deux activités

def main():
    print("=== Superheroes ===")
    hero1 = Superhero("Solaris", "Contrôle du feu", "Soleil")
    hero2 = FlyingHero("Aéroline", "Vent supersonique", "Ciel", 3000)

    hero1.introduce()
    hero1.use_power()

    hero2.introduce()
    hero2.use_power()
    hero2.fly()
    print("Altitude actuelle :", hero2.get_altitude())

    print("\n=== Vehicles in Motion ===")
    vehicles = [Car(), Plane(), Boat()]
    for v in vehicles:
        v.move()

if __name__ == "__main__":
    main()
