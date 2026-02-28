from __future__ import annotations

from fastapi import APIRouter
from pydantic import BaseModel

from app.db import get_pool

router = APIRouter()


class ItemCreate(BaseModel):
    name: str


@router.get("/")
async def list_items():
    pool = await get_pool()
    rows = await pool.fetch("SELECT id, name, created_at FROM items ORDER BY created_at DESC")
    return [dict(r) for r in rows]


@router.post("/", status_code=201)
async def create_item(body: ItemCreate):
    pool = await get_pool()
    row = await pool.fetchrow(
        "INSERT INTO items (name) VALUES ($1) RETURNING id, name, created_at",
        body.name,
    )
    return dict(row)
