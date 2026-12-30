from dataclasses import dataclass, field

# Using @dataclass
@dataclass
class Student:
    name: str
    adm_no: int
    marks: float = 0.0

s1 = Student("Flivian", 101, 80)
s2 = Student("Flivian", 101, 80)
# print(s1)
# print(s1 < s2)


# Using field() function
@dataclass
class Team:
    name: str
    members: list[str] = field(default_factory=list)
    secret_code: str = field(default="", repr=False)

team = Team("Python", ["Flivo", "Alex"])

# print(team)

# Using default_factory
# When a class had mautable fields such as dict, list, tuple, default_factory should be used to create a separate calues for each object
@dataclass()
class Student:
    name: str
    subjects: dict[str] = field(default_factory=dict)
    
s1 = Student("flivian")
s2 = Student("flivian")
s1.subjects["flivo"] = "Mwirigi"
# print(s1.subjects)
# print(s2.subjects)

# Post-Initalization Using post_init()-useful for validating inputs or calculating additional
# attributes using initialized fields
@dataclass
class Rectangle:
    width: float
    height: float
    area: float = field(init=False)
    
    def __post_init__(self):
        self.area = self.width * self.height

rect = Rectangle(4, 3)
# print(rect.area)

# Frozen Dataclasses

@dataclass(frozen=True)
class Student:
    name: str
    roll_no: int

student = Student("Asha", 101)

# student.name = "Ravi"

# Converting Dataclass Objects
