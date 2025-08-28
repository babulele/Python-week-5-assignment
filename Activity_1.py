# class
class Smartphone:
    def __init__(self, brand, model, battery_life):
        self.brand = brand
        self.model = model
        self.battery_life = battery_life  # in hours
    
    def make_call(self, number):
        print(f"{self.brand} {self.model} is calling {number}...")
    
    def check_battery(self):
        print(f"{self.brand} {self.model} has {self.battery_life}% battery left.")


# Derived class (inheritance)
class GamingPhone(Smartphone):
    def __init__(self, brand, model, battery_life, cooling_system):
        super().__init__(brand, model, battery_life)
        self.cooling_system = cooling_system
    
    def play_game(self, game):
        print(f"{self.brand} {self.model} is playing {game} with {self.cooling_system} cooling system!")


# Creating objects
phone1 = Smartphone("Samsung", "Galaxy S24", 85)
gaming_phone = GamingPhone("Asus", "ROG Phone 8", 95, "liquid-cooling")

# Using methods
phone1.make_call("0712345678")
phone1.check_battery()

gaming_phone.make_call("0798765432")
gaming_phone.play_game("PUBG Mobile")
gaming_phone.check_battery()
