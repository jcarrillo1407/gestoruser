
from src.model.user import User

users:list[User] = []

def add_user(user: User):
    users.append(user)
    
def list_users() -> list[User]:
    if(not users):
        return []
    return users

def find_user_by_id(user_id: int) -> User | None:
    for user in users:
        if user.user_id == user_id:
            return user
    return None

