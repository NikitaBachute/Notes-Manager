from src.notes_manager.models.post import Post
from src.notes_manager.models.tag import Tag

def create_tag_repository(tag, db):
    tag=Tag(name=tag.name)

    db.add(tag)
    db.commit()
    db.refresh(tag)

    return tag

def get_tag_repository(tag_id, db):
    return db.query(Tag).filter(Tag.id==tag_id).first()

def add_tag_repository(post, tag, db):
    post.tags.append(tag)

    db.commit()
    db.refresh(post)

    return post