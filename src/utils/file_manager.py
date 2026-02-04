from src.model.user import User

def save_user_to_file(users: list[User], path: str):
    try:
        with open(path, "w", encoding= 'utf-8') as file:
            for user in users:
                file.write(f"{user.user_id},{user.name},{user.age}\n")
    except OSError as e:
        print(f"Error saving users to file: {e}")