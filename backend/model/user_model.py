from config.db import users
from datetime import datetime
from bson import ObjectId


def create_user(username: str, email: str):
    user = {
        "username": username,
        "email": email,
        "created_at": datetime.utcnow(),
        "last_active": datetime.utcnow()
    }
    result = users.insert_one(user)
    return str(result.inserted_id)


def get_user_by_id(user_id: str):
    return users.find_one({"_id": ObjectId(user_id)})


def get_user_by_email(email: str):
    return users.find_one({"email": email})


def update_last_active(user_id: str):
    users.update_one(
        {"_id": ObjectId(user_id)},
        {"$set": {"last_active": datetime.utcnow()}}
    )
