## 메뉴명_router.py로 명명
## users_router, board_router, product_router 등

from fastapi import APIRouter

router = APIRouter(
    prefix="/user",
    tags=["user"],
)

@router.get("")
def user_check():
    return {"status": "user_ok"}