import sys

try:
    password_size = int(input("Password length: "))
except ValueError:
    print("Password length must be between 1 and 100 characters")
    sys.exit(1)

if password_size < 1 or password_size > 100:
    print("Password length must be between 1 and 100 characters")
    sys.exit(1)