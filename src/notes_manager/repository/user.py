from src.notes_manager.models.user import User
from src.notes_manager.models.profile import Profile
from sqlalchemy.orm import joinedload


def create_user_repository(user, db):
    user = User(name=user.name, email=user.email)

    db.add(user)
    db.commit()
    db.refresh(user)

    return user


def get_user_repository(user_id, db):
    return db.query(User).options(joinedload(User.profile)).filter(User.id == user_id).first()


def create_profile_repository(profile, user, db):
    profile = Profile(username=profile.username, bio=profile.bio)

    profile.user = user

    db.add(profile)
    db.commit()
    db.refresh(profile)
    return profile
