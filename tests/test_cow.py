from farm.cow import Cow
from farm.animal import Animal

class TestCow:
    def test_initialize_sets_milk_to_zero(self):
        cow = Cow()
        assert cow.milk == 0

    def test_initialize_sets_energy_to_zero(self):
        cow = Cow()
        assert cow.energy == 0

    def test_feed_adds_energy(self):
        cow = Cow()
        cow.feed()
        assert cow.energy == 1

    def test_feed_adds_milk(self):
        cow = Cow()
        cow.feed()
        assert cow.milk == 2

    def test_talk_returns_moo(self):
        cow = Cow()
        assert cow.talk() == "moo"

    def test_feed_extends_method(self):
        # Bu test Cow sınıfının Animal'dan türediğini 
        # ve feed metodunun Animal.feed()'i çağırdığını doğrular.
        cow = Cow()
        assert isinstance(cow, Animal)
        cow.feed()
        assert cow.energy == 1