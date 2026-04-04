from src.notes_manager.db.session import get_db
from src.notes_manager.services.user import (
    create_user_service,
    UserNotFoundException,
    UserCreationException,
    get_user_service,
    create_profile_service,
    DuplicateProfileException,
    delete_user_service,
    update_profile_service,
    ProfileNotFoundException
)
from src.notes_manager.schemas.user import UserBase, UserResponse, UserProfileResponse
from src.notes_manager.schemas.profile import ProfileBase, ProfileResponse, ProfileUpdate
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import APIRouter, Depends, HTTPException, status
from uuid import UUID

router = APIRouter()


@router.post("/users", response_model=UserResponse)
def create_user(user: UserBase, db: Session = Depends(get_db)):
    try:
        return create_user_service(user, db)
    except UserCreationException as e:
        raise HTTPException(status_code=400, detail=str(e))  # check this
    except IntegrityError:
        raise HTTPException(
            status_code=409,
            detail="User with the given username or email already exists",
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/users/{user_id}", response_model=UserProfileResponse)
def get_user(user_id: UUID, db: Session = Depends(get_db)):
    try:
        return get_user_service(user_id, db)
    except UserNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.post("/users/{user_id}/profile", response_model=ProfileResponse)
def create_profile(profile: ProfileBase, user_id: UUID, db:Session=Depends(get_db)):
    try:
        return create_profile_service(profile, user_id, db)
    except UserNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))
    except DuplicateProfileException as e:
        raise HTTPException(status_code=409, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: UUID, db:Session=Depends(get_db)):
    try:
        delete_user_service(user_id, db)
    except UserNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=404, detail="Could not delete user")
    

@router.patch("/users/{user_id}")
def update_profile(user_id: UUID, profile: ProfileUpdate, db:Session=Depends(get_db)):
    try:
        return update_profile_service(user_id, profile, db)
    except UserNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))
    except ProfileNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Could not update user")
    

