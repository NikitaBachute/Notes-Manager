from src.notes_manager.repository.post import (
    create_post_repository,
    delete_post_repository,
    get_post_repository,
)
from src.notes_manager.repository.user import get_user_repository
from src.notes_manager.services.user import UserNotFoundException


class PostNotFoundException(Exception):
    pass


def create_post_service(user_id, post, db):
    db_user = get_user_repository(user_id, db)

    if not db_user:
        raise UserNotFoundException("User not found")

    return create_post_repository(db_user, post, db)


def get_posts_service(user_id, db):
    db_user = get_user_repository(user_id, db)

    if not db_user:
        raise UserNotFoundException("User Not Found")

    return db_user.posts


def delete_post_service(post_id, user_id, db):
    db_user = get_user_repository(user_id, db)
    db_post = get_post_repository(post_id, db)

    if not db_user:
        raise UserNotFoundException("User Not Found")
    if not db_post:
        raise PostNotFoundException("Post Not Found")

    db_user.posts.remove(db_post)

    delete_post_repository(db_post, db)
