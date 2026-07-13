from pydantic import BaseModel
from typing import Literal


class create_game_request(BaseModel):
    game_name: str
    developer: str
    genre: Literal["Hành động", "Nhập vai", "Thể thao", "Chiến thuật", "Phiêu lưu"]
    price: str
