# smartphone.py

# Parent class
class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.__battery = battery  # Encapsulation (private attribute)

    # Method to display smartphone details
    def phone_info(self):
        return f"{self.brand} {self.model} | Storage: {self.storage}GB | Battery: {self.__battery}mAh"

    # Method to charge the phone
    def charge(self, amount):
        self.__battery += amount
        print(f"{self.model} charged. Current battery: {self.__battery}mAh")

    # Getter method for battery (encapsulation)
    def get_battery(self):
        return self.__battery


# Child class (Inheritance)
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, battery, cooling_system):
        # Call the parent constructor
        super().__init__(brand, model, storage, battery)
        self.cooling_system = cooling_system

    # Overriding method (Polymorphism)
    def phone_info(self):
        return f"{self.brand} {self.model} [Gaming Edition] | Storage: {self.storage}GB | Cooling: {self.cooling_system}"


# Creating objects
phone1 = Smartphone("Samsung", "S23 Ultra", 512, 5000)
phone2 = GamingPhone("Asus", "ROG 7", 256, 6000, "Liquid Cooling")

# Testing methods
print(phone1.phone_info())
phone1.charge(500)
print("Battery:", phone1.get_battery())

print("\n--- Gaming Phone Details ---")
print(phone2.phone_info())
