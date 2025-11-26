from typing import Dict
from fastapi import FastAPI, HTTPException

from src.storage import data
from src.models import Term, TermUpdate

app = FastAPI(
    title="Glossary API",
    description="Простое API для хранения и управления терминологией.",
    version="1.0.0",
)

@app.get("/", response_model=Dict[str, Term])
async def list_terms():
    """Получить все термины."""
    return data


@app.get("/term/{key}", response_model=Term)
async def get_term(key: str):
    """Получить термин по ключу."""
    if key not in data:
        raise HTTPException(404, f"Термин '{key}' не найден")
    return data[key]


@app.post("/term/{key}", response_model=Term, status_code=201)
async def create_term(key: str, term: Term):
    """Добавить новый термин."""
    if key in data:
        raise HTTPException(400, f"Термин '{key}' уже существует")
    data[key] = term
    return term


@app.put("/term/{key}", response_model=Term)
async def update_term(key: str, update: TermUpdate):
    """Обновить существующий термин."""
    if key not in data:
        raise HTTPException(404, f"Термин '{key}' не найден")

    stored = data[key]

    updated = stored.model_copy(
        update=update.model_dump(exclude_unset=True)
    )

    data[key] = updated
    return updated


@app.delete("/term/{key}", response_model=Term)
async def delete_term(key: str):
    """Удалить термин."""
    if key not in data:
        raise HTTPException(404, f"Термин '{key}' не найден")

    return data.pop(key)