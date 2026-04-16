from app.repositories.filme_repository import *


def format_filme(filme):
    filme["_id"] = str(filme["_id"])
    return filme


def get_all_filmes_service():
    filmes = get_all_filmes()
    return [format_filme(filme) for filme in filmes]


def create_filme_service(filme):
    result = create_filme(filme.model_dump())
    return {"message": "filme created", "id": str(result.inserted_id)}


def get_filme_by_id_service(filme_id):
    try:
        filme = get_filme_by_id(filme_id)
    except:
        return {"error": "Invalid id"}

    if not filme:
        return {"error": "filme not found"}
    return format_filme(filme)


def update_filme_service(filme_id, filme):
    try:
        result = update_filme(filme_id, filme.model_dump(exclude_none=True))
    except:
        return {"error": "Invalid id"}

    if result.matched_count == 0:
        return {"error": "filme not found"}
    return {"message": "Filme updated"}


def delete_filme_service(filme_id):
    try:
        result = delete_filme(filme_id)
    except:
        return {"error": "Invalid id"}

    if result.deleted_count == 0:
        return {"error": "filme not found"}

    return {"message": "filme was deleted"}
