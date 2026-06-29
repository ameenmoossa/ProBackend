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


async def get_tasks(db, project_id: str = None, assignee_id: str = None, skip: int = 0, limit: int = 100):
    query = {}
    if project_id:
        query["project_id"] = project_id
    if assignee_id:
        query["assignee_id"] = assignee_id
    cursor = db["tasks"].find(query).skip(skip).limit(limit)
    return [_normalize(doc) async for doc in cursor]


async def get_task(db, task_id: str):
    query_id = ObjectId(task_id) if ObjectId.is_valid(task_id) else task_id
    doc = await db["tasks"].find_one({"_id": query_id})
    return _normalize(doc)


async def create_task(db, task):
    now = datetime.utcnow()
    insert_doc = {
        "title": task.title,
        "description": task.description,
        "status": task.status or "TODO",
        "priority": task.priority or "MEDIUM",
        "project_id": task.projectId,
        "assignee_id": task.assigneeId,
        "due_date": task.dueDate,
        "created_at": now,
        "updated_at": now,
    }
    res = await db["tasks"].insert_one(insert_doc)
    created = await db["tasks"].find_one({"_id": res.inserted_id})
    return _normalize(created)


async def update_task(db, task_id: str, task_update):
    query_id = ObjectId(task_id) if ObjectId.is_valid(task_id) else task_id
    update_data = task_update.model_dump(exclude_unset=True)
    update_data["updated_at"] = datetime.utcnow()
    await db["tasks"].update_one({"_id": query_id}, {"$set": update_data})
    doc = await db["tasks"].find_one({"_id": query_id})
    return _normalize(doc)


async def delete_task(db, task_id: str):
    query_id = ObjectId(task_id) if ObjectId.is_valid(task_id) else task_id
    doc = await db["tasks"].find_one({"_id": query_id})
    await db["tasks"].delete_one({"_id": query_id})
    return _normalize(doc)