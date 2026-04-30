import hashlib, bcrypt


def hash_password_and_get_record(password, algorithm, salt):

    combined = (password + salt).encode("utf-8")
    hash = None
    if algorithm == "sha256":
        hash = hashlib.sha256(combined).hexdigest()
    elif algorithm == "sha512":
        hash = hashlib.sha512(combined).hexdigest()
    elif algorithm == "md5":
        hash = hashlib.md5(combined).hexdigest()
    else:
        hash = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")

    record = {
        "algorithm": algorithm,
        "salt": salt if algorithm != "bcrypt" else None,
        "hash": hash,
    }
    return record
