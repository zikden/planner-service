from fastapi import APIRouter

router = APIRouter(tags=["Test"])


@router.get("/", description="Проверка ручки")
def test() -> dict:
    return {"hello": "world!"}
