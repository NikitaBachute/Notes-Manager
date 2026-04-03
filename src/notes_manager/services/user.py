from src.notes_manager.repository.user import (
    create_user_repository,
    get_user_repository,
    create_profile_repository,
    delete_user_repository,
    update_profile_repository
)


class UserNotFoundException(Exception):
    pass


class UserCreationException(Exception):
    pass


class DuplicateProfileException(Exception):
    pass

class ProfileNotFoundException(Exception):
    pass


def create_user_service(user, db):
    user = create_user_repository(user, db)

    if not user:
        raise UserCreationException("Failed to create user")

    return user


def get_user_service(user_id, db):
    user = get_user_repository(user_id, db)

    if not user:
        raise UserNotFoundException("User does not exist")

    return user


def create_profile_service(profile, user_id, db):
    user = get_user_repository(user_id, db)

    if not user:
        raise UserNotFoundException("User not found")

    if user.profile:
        raise DuplicateProfileException("Profile already exists")

    return create_profile_repository(profile, user, db)

def delete_user_service(user_id, db):
    user=get_user_repository(user_id, db)

    if not user:
        raise UserNotFoundException("Invalid User. Cannot delete.")
    
    delete_user_repository(user_id, db)

def update_profile_service(user_id, profile, db):
    db_user=get_user_repository(user_id, db)

    if not db_user:
        raise UserNotFoundException("User not found")
    if not db_user.profile:
        raise ProfileNotFoundException("User does not have a profile")
    
    return update_profile_repository(db_user, profile, db)

    



