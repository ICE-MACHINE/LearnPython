from Person import Person
class Employment(Person):

    def __init__(self, name,age, city, position, salary):
        super().__init__(name, age, city)
        self.position = position
        self.salary = salary

    def __repr__(self):
        return f"Employment(name={self.name!r}, age={self.age}, city={self.city!r}, position={self.position!r}, salary={self.salary})"
    def greet(self) -> str:
        return f"Hello, my name is {self.name} and I am a {self.position}."
