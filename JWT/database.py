# database.py
from JWT.utils import hash_password

# Dummy in-memory DB
fake_users_db = {
    "naveen": {
        "username": "naveen",
        "hashed_password": hash_password("secret123")
    }
}
