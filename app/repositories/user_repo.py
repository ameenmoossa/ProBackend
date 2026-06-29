from __future__ import annotations

from typing import Any, Optional
from datetime import datetime
from bson import ObjectId

from app.core.security import get_password_hash
from app.schemas.user import UserCreate


def _normalize_user(doc: Optional[dict[str, Any]]):
    if not doc:
        return None
    doc = dict(doc)
    if "_id" in doc:
        doc["id"] = str(doc.pop("_id"))
    # Keep field names expected by schemas/models
    if "avatarUrl" not in doc and "avatar_url" in doc:
        doc["avatarUrl"] = doc.get("avatar_url")
    return doc


async def get_user_by_email(db, email: str):
    print("[user_repo] get_user_by_email email=", email)
    doc = await db["users"].find_one({"email": email})
    print("[user_repo] find_one returned doc?", bool(doc))
    return _normalize_user(doc)



async def get_user_by_id(db, user_id: str):
    if ObjectId.is_valid(user_id):
        query_id = ObjectId(user_id)
    else:
        query_id = user_id
    doc = await db["users"].find_one({"_id": query_id})
    return _normalize_user(doc)


async def create_user(db, user: UserCreate):
    hashed_password = get_password_hash(user.password)

    insert_doc = {
        "name": user.name,
        "email": user.email,
        "hashed_password": hashed_password,
        "role": user.role,
        "avatar_url": user.avatarUrl,
        "created_at": datetime.utcnow(),
    }

    res = await db["users"].insert_one(insert_doc)
    created = await db["users"].find_one({"_id": res.inserted_id})
    return _normalize_user(created)


async def search_users(db, search: str = "", skip: int = 0, limit: int = 100):
    """Search users by name or email."""
    query = {}
    if search:
        query = {
            "$or": [
                {"name": {"$regex": search, "$options": "i"}},
                {"email": {"$regex": search, "$options": "i"}},
            ]
        }
    cursor = db["users"].find(query).skip(skip).limit(limit)
    return [_normalize_user(doc) async for doc in cursor]

