from fastapi import FastAPI, HTTPException, status, Depends
from sqlalchemy.orm import Session
from database import Base, get_db, engine
from schema import create_game_request
from typing import Literal
from game_service import (
    get_all,
    get_game_detail,
    add_game,
    update_game,
    delete_game,
    find_game_by_dev,
    find_game_by_gerne,
    sort_game,
    stats_game,
)

app = FastAPI()


Base.metadata.create_all(bind=engine)


@app.get("/", status_code=status.HTTP_200_OK)
def check_health():
    return {"message": "API đang chạy"}


@app.get("/games", status_code=status.HTTP_200_OK)
def get_all_game(db: Session = Depends(get_db)):
    all = get_all(db)
    if all == []:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy danh sách game",
        )

    return {"message": "Lấy danh sách game thành công", "data": all}


@app.get(" /games/{game_id}", status_code=status.HTTP_200_OK)
def get_detail(game_id: int, db: Session = Depends(get_db)):
    game = get_game_detail(game_id, db)
    if game is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Không tìm thấy game "
        )

    return {"message": "Lấy chi tiết game thành công", "data": game}


@app.post("/games", status_code=status.HTTP_201_CREATED)
def create_game(game: create_game_request, db: Session = Depends(get_db)):
    new_game = add_game(game, db)

    return {"message": "Thêm mới game thành công", "data": new_game}


@app.put("/games/{game_id}", status_code=status.HTTP_200_OK)
def up_game(game: create_game_request, game_id: int, db: Session = Depends(get_db)):
    game = update_game(game, game_id, db)
    if game is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy game cần cập nhật",
        )

    return {"message": "Cập nhật game thành công", "data": game}


@app.delete(" /games/{game_id}", status_code=status.HTTP_200_OK)
def de_game(game_id: int, db: Session = Depends(get_db)):
    game = delete_game(game_id, db)
    if game is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy game cần xóa",
        )

    return {"message": "Xóa game thành công", "data": game}


@app.get("/games/search", status_code=status.HTTP_200_OK)
def find_game(gerne: str, db: Session = Depends(get_db)):
    game = find_game_by_gerne(db, gerne)
    if not game:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy game cần tìm",
        )

    return {"message": "Tìm game thành công", "data": game}


@app.get("/games/filter", status_code=status.HTTP_200_OK)
def filter_game(dev: str, db: Session = Depends(get_db)):
    game = find_game_by_dev(dev, db)
    if not game:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy game cần tìm",
        )

    return {"message": "Tìm game thành công", "data": game}


@app.get("/games/sort", status_code=status.HTTP_200_OK)
def sort_games(
    sort_by: Literal["price", "release_year"] = "price",
    order: Literal["asc", "desc"] = "desc",
    db: Session = Depends(get_db),
):
    game_list = sort_game(db, sort_by, order)

    return {
        "message": "Lấy danh sách game thành công",
        "data": game_list,
    }


@app.get("/games/stats", status_code=status.HTTP_200_OK)
def game_stats(db: Session = Depends(get_db)):
    stats = stats_game(db)
    if not stats:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không có dữ liệu game để thống kê",
        )

    return {
        "message": "Thống kê game theo thể loại thành công",
        "data": stats,
    }
