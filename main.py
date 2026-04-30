from core.input import get_password_and_algorithm
from core.salt import generate_salt
from core.hash import hash_password_and_get_record
from core.get_or_store import serialize_and_store, deserialize_and_load
from core.verify import verify_password


def main():
    try:
        allowed_options = ["create", "verify"]
        option = (
            input("Enter 'create' to hash a password or 'verify' to check a password: ")
            .strip()
            .lower()
        )
        if option not in allowed_options:
            print("Invalid option. Please enter 'create' or 'verify'.")
            return
        if option == "create":
            password, algorithm = get_password_and_algorithm()
            salt = generate_salt()
            record = hash_password_and_get_record(password, algorithm, salt)
            result = serialize_and_store(record)
            print(f"Data stored successfully: {result}")
        else:
            password = input("Enter the password to verify: ")
            record = deserialize_and_load()
            is_valid = verify_password(record, password)
            if is_valid:
                print("Password is valid.")
            else:
                print("Password is invalid.")
    except ValueError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
