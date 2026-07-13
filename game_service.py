from sqlalchemy.orm import Session
from model import game_model
from schema import create_game_request
from sqlalchemy import func


def get_all(db: Session):
    game_list = db.query(game_model).all()

    return game_list


def get_game_detail(db: Session, game_id: int):
    game = db.query(game_model).filter(game_model.id == game_id).first()
    return game


def add_game(db: Session, game: create_game_request):
    new_game = game_model(**game.model_dump())
    db.add(new_game)
    db.commit()
    db.refresh(new_game)
    return new_game


def update_game(db: Session, game_id: int, game: create_game_request):
    game_update = db.query(game_model).filter(game_model.id == game_id).first()
    if game_update is None:
        return None

    for key, value in game.model_dump().items():
        setattr(game_update, key, value)

    db.commit()
    db.refresh(game_update)
    return game_update


def delete_game(db: Session, game_id: int):
    game_delete = db.query(game_model).filter(game_model.id == game_id).first()
    if game_delete is None:
        return None

    db.delete(game_delete)
    db.commit()
    return game_delete


def find_game_by_gerne(db: Session, gerne: str):
    game_list = db.query(game_model).filter(game_model.genre.like(f"%{gerne}%")).all()

    return game_list


def find_game_by_dev(db: Session, dev: str):
    game_list = (
        db.query(game_model).filter(game_model.developer.ilike(f"%{dev}%")).all()
    )

    return game_list


def sort_game(db: Session, sort_by: str = "price", order: str = "desc"):
    query = db.query(game_model)

    if sort_by == "release_year":
        if order == "asc":
            query = query.order_by(game_model.release_year.asc())
        else:
            query = query.order_by(game_model.release_year.desc())
    else:
        if order == "asc":
            query = query.order_by(game_model.price.asc())
        else:
            query = query.order_by(game_model.price.desc())

    return query.all()


def stats_game(db: Session):
    return (
        db.query(game_model.genre, func.count(game_model.id).label("total"))
        .group_by(game_model.genre)
        .all()
    )
