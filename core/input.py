def get_password_and_algorithm():
    allowed_algorithms = ["sha256", "sha512", "md5", "bcrypt"]
    password = input("Enter your password: ")
    algorithm = input("Enter the hashing algorithm (e.g., sha256, sha512): ")

    if not password:
        raise ValueError("Password cannot be empty.")

    if not algorithm:
        raise ValueError("Hashing algorithm cannot be empty.")

    if algorithm not in allowed_algorithms:
        raise ValueError("Invalid hashing algorithm.")

    return password, algorithm
