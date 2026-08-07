from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from schemas.book_schema import BookCreateSchema, BookResponseSchema
from services import book_service

router = APIRouter(prefix="/api/v1/books", tags=["Book Controller"])

@router.post("", response_model=BookResponseSchema, status_code=201)
def create_book_api(book_in: BookCreateSchema, db: Session = Depends(get_db)):
    return book_service.create_book(db, book_in)
