obj1 = {
    "name": "Alice",
    "age": 30,
    "city": "New York"
}
obj2 = obj1

obj2["age"] = 31
print(obj1["age"])  # Output: 31
obj3 = obj1.copy()
obj3["age"] = 32
print(obj1["age"])  # Output: 31

from typing import Optional


class Person:
    name: str
    age: int

    def __init__(self, name: str, age: int, city: Optional[str] = None) -> None:
        self.name = name
        self.age = age
        self.city = city

    def __repr__(self) -> str:
        return f"Person(name={self.name!r}, age={self.age}, city={self.city!r})"


# Example usage
p = Person("Alice", 30, "New York")
print(p)

