from src.notes_manager.models.user import User
from src.notes_manager.models.profile import Profile
from sqlalchemy.orm import joinedload


def create_user_repository(user, db):
    db_user = User(name=user.name, email=user.email)

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user


def get_user_repository(user_id, db):
    return (
        db.query(User)
        .options(joinedload(User.profile))
        .filter(User.id == user_id)
        .first()
    )


def create_profile_repository(profile, user, db):
    profile = Profile(username=profile.username, bio=profile.bio)

    profile.user = user

    db.add(profile)
    db.commit()
    db.refresh(profile)
    return profile


def delete_user_repository(user_id, db):
    db_user = db.query(User).filter(User.id == user_id).first()
    db.delete(db_user)
    db.commit()


def update_profile_repository(db_user, profile, db):
    if profile.username is not None:
        db_user.profile.username = profile.username

    if profile.bio is not None:
        db_user.profile.bio = profile.bio

    db.commit()
    db.refresh(db_user)

    return db_user
