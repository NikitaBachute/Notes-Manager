from src.notes_manager.db.session import get_db
from src.notes_manager.services.tag import create_tag_service, add_tag_service, NotFoundException, AlreadyExistsException
from src.notes_manager.schemas.tag import TagCreate
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import APIRouter, Depends, HTTPException, status
from uuid import UUID

router = APIRouter()

@router.post("/tags")
def create_tag(tag: TagCreate, db:Session=Depends(get_db)):
    try:
        return create_tag_service(tag, db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.get("/posts/{post_id}/tags")
def add_tag(post_id: UUID, tag_id: UUID, db:Session=Depends(get_db)):
    try:
        return add_tag_service(post_id, tag_id, db)
    except NotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))
    except AlreadyExistsException as e:
        raise HTTPException(status_code=409, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))