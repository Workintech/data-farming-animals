from farm.animal import Animal

class Chicken(Animal):
    
    def __init__(self, gender):
        super().__init__() 
        self.gender = gender
        self.eggs = 0
        
    def feed(self):
        """
        Increases the chicken's energy by 1 and adds 2 eggs if the chicken is female.

        This method overrides the `feed` method from the `Animal` class.
        """
        super().feed()
        if self.gender == "female":
            self.eggs += 2 
   
            
    def talk(self):
        """
        Returns the sound made by the chicken based on its gender.

        Returns:
            str: "cock-a-doodle-doo" if the chicken is male, "cluck cluck" if female.
        """
        match self.gender:
            case "female":
                return "cluck cluck"
            case "male":
                return "cock-a-doodle-doo"
            case _:  # Default case
                return "Unknown gender"