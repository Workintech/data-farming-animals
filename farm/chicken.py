from farm.animal import Animal

class Chicken(Animal):
    def __init__(self, gender): # sex yerine gender
        super().__init__()
        self.gender = gender    # sex yerine gender
        self.eggs = 0

    def talk(self):
        if self.gender == "female":
            return "cluck cluck"
        return "cock-a-doodle-doo"

    def feed(self):
        super().feed()
        if self.gender == "female":
            self.eggs += 2