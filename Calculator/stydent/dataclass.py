from dataclasses  import dataclass

@dataclass
class Person:
    Name=str
    id=int=None 
    Class=int=None   

a=Person("Darshan",12,12)
print(a)