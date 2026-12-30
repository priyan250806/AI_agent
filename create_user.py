"""Create or reset the database login:  py create_user.py"""
from getpass import getpass
from auth import create_user

user_id = input("New user ID: ")
password = getpass("Password (8+ characters, nothing shows while typing): ")
if password != getpass("Type it again: "):
    raise SystemExit("Passwords do not match.")
try:
    create_user(user_id, password)
except ValueError as e:
    raise SystemExit(str(e))
print("User saved.")
