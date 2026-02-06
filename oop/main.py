from Person import Person
from Employment import Employment

p1: Person = Person("Alice", 30, "New York")
p2: Employment = Employment("Bob", 40, "Los Angeles", "Manager", 80000)
print(p1)
print(p2)
print(p1.greet())
print(p2.greet())