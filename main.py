from core.input import get_password_and_algorithm


def main():
    try:
        password, algorithm = get_password_and_algorithm()
        print(f"Password: {password}")
        print(f"Hashing Algorithm: {algorithm}")
    except ValueError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
