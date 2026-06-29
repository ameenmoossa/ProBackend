from __future__ import annotations
from datetime import datetime
from typing import Optional, Any
from bson import ObjectId


def _normalize(doc: Optional[dict[str, Any]]):
    if not doc:
        return None
    doc = dict(doc)
    if "_id" in doc:
        doc["id"] = str(doc.pop("_id"))
    return doc


async def get_projects(db, skip: int = 0, limit: int = 100):
    cursor = db["projects"].find().skip(skip).limit(limit)
    return [_normalize(doc) async for doc in cursor]


async def get_project(db, project_id: str):
    query_id = ObjectId(project_id) if ObjectId.is_valid(project_id) else project_id
    doc = await db["projects"].find_one({"_id": query_id})
    return _normalize(doc)


async def create_project(db, project):
    now = datetime.utcnow()
    insert_doc = {
        "name": project.name,
        "description": project.description,
        "status": project.status or "ACTIVE",
        "created_at": now,
        "updated_at": now,
    }
    res = await db["projects"].insert_one(insert_doc)
    created = await db["projects"].find_one({"_id": res.inserted_id})
    return _normalize(created)


async def update_project(db, project_id: str, project_update):
    query_id = ObjectId(project_id) if ObjectId.is_valid(project_id) else project_id
    update_data = project_update.model_dump(exclude_unset=True)
    update_data["updated_at"] = datetime.utcnow()
    await db["projects"].update_one({"_id": query_id}, {"$set": update_data})
    doc = await db["projects"].find_one({"_id": query_id})
    return _normalize(doc)


async def delete_project(db, project_id: str):
    query_id = ObjectId(project_id) if ObjectId.is_valid(project_id) else project_id
    doc = await db["projects"].find_one({"_id": query_id})
    await db["projects"].delete_one({"_id": query_id})
    return _normalize(doc)