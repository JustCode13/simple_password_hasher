import hashlib, bcrypt


def verify_password(record, password):
    algorithm = record.get("algorithm")
    salt = record.get("salt")
    stored_hash = record.get("hash")

    if algorithm == "sha256":
        combined = (password + salt).encode("utf-8")
        hash = hashlib.sha256(combined).hexdigest()
    elif algorithm == "sha512":
        combined = (password + salt).encode("utf-8")
        hash = hashlib.sha512(combined).hexdigest()
    elif algorithm == "md5":
        combined = (password + salt).encode("utf-8")
        hash = hashlib.md5(combined).hexdigest()
    else:
        password_bytes = password.encode("utf-8")
        stored_hash_bytes = stored_hash.encode("utf-8")
        return bcrypt.checkpw(password_bytes, stored_hash_bytes)

    return hash == stored_hash
