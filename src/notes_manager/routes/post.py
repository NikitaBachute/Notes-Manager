from src.notes_manager.db.session import get_db
from src.notes_manager.services.user import UserNotFoundException
from src.notes_manager.services.post import create_post_service, get_posts_service, delete_post_service, PostNotFoundException
from src.notes_manager.schemas.post import PostBase, GetPostsResponse
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import APIRouter, Depends, HTTPException, status
from uuid import UUID

router=APIRouter()

@router.post("/posts/{user_id}", status_code=status.HTTP_201_CREATED)
def create_post(user_id: UUID, post: PostBase, db:Session=Depends(get_db)):
    try:
        return create_post_service(user_id, post, db)
    except UserNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))
    except IntegrityError as e:
        raise HTTPException(status_code=409, detail="Post with this title alreasy exists")
    except Exception as e:
        raise HTTPException(status_code=500, detail="Could not create post")
    
@router.delete("/posts/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(post_id: UUID, user_id: UUID, db:Session=Depends(get_db)):
    try:
        delete_post_service(post_id, user_id, db)
    except UserNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))
    except PostNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Could not delete post")
    
@router.get("/posts/{user_id}", response_model=GetPostsResponse)
def get_posts(user_id:UUID, db:Session=Depends(get_db)):
    try:
        posts = get_posts_service(user_id, db)
        return {
            "posts": posts
        }
    except UserNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Could not delete post")

