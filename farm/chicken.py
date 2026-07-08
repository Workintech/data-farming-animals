from farm.animal import Animal

class Chicken(Animal):
    
    def __init__(self, gender):
        self.energy = 0
        self.gender = gender
            
    def talk(self):
        match self.gender:
            case "female":
                return "cluck cluck"
            case "male":
                return "cock-a-doodle-doo"
            case _:  # Default case
                return "Unknown gender"