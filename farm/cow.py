from farm.animal import Animal

class Cow(Animal):
    def __init__(self):
        super().__init__() # Parent'ın energy=0 atamasını çalıştırır
        self.milk = 0

    def talk(self):
        return "moo"

    def feed(self):
        super().feed() # Energy'yi 1 artırır
        self.milk += 2 # İneğe özel davranış: 2 litre süt ekle