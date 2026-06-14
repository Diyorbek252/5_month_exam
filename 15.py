from typing import NamedTuple

class Person(NamedTuple):
    name: str
    age: int
    email : str = None


    def set_age(self, new_age):
        self.age = new_age
        

p = Person('John', 19)

Person().set_age() # bu xato narsa chunki tuple immuteble hisoblanadi



from dataclasses import dataclass

@dataclass
class Person:
    name : str
    age : int

    def set_age(self, new_age):
        self.age = new_age


p = Person("asds", 18)

Person().set_age() # bu togri yondashuv chunki dataclass mutable hisoblanadi

