from src.notes_manager.models.post import Post
from src.notes_manager.models.user import User

def create_post_repository(db_user, post, db):
    post=Post(title=post.title, content=post.content)

    post.user=db_user

    db.add(post)
    db.commit()
    db.refresh(post)

    return post

def get_post_repository(post_id, db):
    return db.query(Post).filter(Post.id==post_id).first()

def delete_post_repository(db_post, db):
    db.delete(db_post)
    db.commit()