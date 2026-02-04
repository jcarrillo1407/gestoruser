

from dataclasses import dataclass

@dataclass
class User:
    user_id: int
    name: str
    age: int
    
    def to_dict(self):
        return {
            "user_id": self.user_id,
            "name": self.name,
            "age": self.age
        }