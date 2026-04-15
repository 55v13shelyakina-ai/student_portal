"""Simple Student Portal Application"""


def main():
    print("Student Portal System")


def login(username):
    print(f"MASTER: User {username} successfully authenticated.")
    print(f"FEATURE: Welcome {username}!!! You are now logged in.")


def logout(username):
    print(f"User {username} logged out.")


if __name__ == "__main__":
    main()