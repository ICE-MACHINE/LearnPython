from typing import Optional
class Person:
    def __init__(self, name: str, age: int, city: Optional[str] = None) -> None:
        self.name = name
        self.age = age
        self.city = city

    def __repr__(self) -> str:
        return f"Person(name={self.name!r}, age={self.age}, city={self.city!r})"
    
    def greet(self) -> str:
        return f"Hello, my name is {self.name} and I am {self.age} years old."
    def is_adult(self) -> bool:
        return self.age >= 18
    def move_to(self, new_city: str) -> None:
        self.city = new_city