from src.notes_manager.repository.tag import create_tag_repository, get_tag_repository, add_tag_repository
from src.notes_manager.repository.post import get_post_repository

class NotFoundException(Exception):
    pass

class AlreadyExistsException(Exception):
    pass


def create_tag_service(tag, db):
    return create_tag_repository(tag, db)


def add_tag_service(post_id, tag_id, db):
    post=get_post_repository(post_id, db)
    tag=get_tag_repository(tag_id, db)

    if not post:
        raise NotFoundException("Post not found")
    if not tag:
        raise NotFoundException("Tag not found")
    
    if tag in post.tags:
        raise AlreadyExistsException("Tag already exists in post")

    post = add_tag_repository(post, tag, db)

    return {
        "name": post.title,
        "tags": post.tags
    }

