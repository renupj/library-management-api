from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from fastapi import HTTPException
from typing import List

import models
import schemas

from database import engine, SessionLocal

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def home():
    return {"message": "Library Management API"}

@app.post("/books")
def create_book(book: schemas.BookCreate, db: Session = Depends(get_db)):
    new_book = models.Book(
        title=book.title,
        author=book.author,
        category=book.category,
        available_copies=book.available_copies
    )

    db.add(new_book)
    db.commit()
    db.refresh(new_book)@app.get("/books")

    return new_book


def get_books(db: Session = Depends(get_db)):
    books = db.query(models.Book).all()
    return books 

@app.get("/books/{book_id}")
def get_book(book_id: int, db: Session = Depends(get_db)):
    book = db.query(models.Book).filter(models.Book.id == book_id).first()

    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    return book

@app.delete("/books/{book_id}")
def delete_book(book_id: int, db: Session = Depends(get_db)):
    book = db.query(models.Book).filter(models.Book.id == book_id).first()

    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    db.delete(book)
    db.commit()

    return {"message": "Book deleted successfully"}

@app.put("/books/{book_id}")
def update_book(
    book_id: int,
    updated_book: schemas.BookCreate,
    db: Session = Depends(get_db)
):
    book = db.query(models.Book).filter(models.Book.id == book_id).first()

    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    book.title = updated_book.title
    book.author = updated_book.author
    book.category = updated_book.category
    book.available_copies = updated_book.available_copies

    db.commit()
    db.refresh(book)

    return book  

@app.post("/members")
def create_member(member: schemas.MemberCreate,
                  db: Session = Depends(get_db)):

    new_member = models.Member(
        name=member.name,
        email=member.email
    )

    db.add(new_member)
    db.commit()
    db.refresh(new_member)

    return new_member

@app.get("/members")
def get_members(db: Session = Depends(get_db)):
    return db.query(models.Member).all()

@app.get("/members/{member_id}")
def get_member(member_id: int,
               db: Session = Depends(get_db)):

    member = db.query(models.Member)\
               .filter(models.Member.id == member_id)\
               .first()

    if not member:
        raise HTTPException(
            status_code=404,
            detail="Member not found"
        )

    return member  

@app.post("/issue")
def issue_book(
    issue: schemas.IssueBookCreate,
    db: Session = Depends(get_db)
):
    book = db.query(models.Book)\
             .filter(models.Book.id == issue.book_id)\
             .first()

    if not book:
        raise HTTPException(
            status_code=404,
            detail="Book not found"
        )

    member = db.query(models.Member)\
               .filter(models.Member.id == issue.member_id)\
               .first()

    if not member:
        raise HTTPException(
            status_code=404,
            detail="Member not found"
        )

    if book.available_copies <= 0:
        raise HTTPException(
            status_code=400,
            detail="Book not available"
        )

    issued_book = models.IssueBook(
        book_id=issue.book_id,
        member_id=issue.member_id
    )

    book.available_copies -= 1

    db.add(issued_book)
    db.commit()

    return {"message": "Book issued successfully"}

@app.post("/return/{book_id}")
def return_book(book_id: int, db: Session = Depends(get_db)):

    issued_book = db.query(models.IssueBook)\
                    .filter(models.IssueBook.book_id == book_id)\
                    .first()

    if not issued_book:
        raise HTTPException(
            status_code=404,
            detail="Issued book record not found"
        )

    book = db.query(models.Book)\
             .filter(models.Book.id == book_id)\
             .first()

    book.available_copies += 1

    db.delete(issued_book)
    db.commit()

    return {"message": "Book returned successfully"}

@app.get("/issued-books")
def get_issued_books(db: Session = Depends(get_db)):
    return db.query(models.IssueBook).all()

@app.get("/search")
def search_books(title: str, db: Session = Depends(get_db)):
    books = db.query(models.Book)\
              .filter(models.Book.title.contains(title))\
              .all()

    return books   

@app.get("/books")
def get_books(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    books = db.query(models.Book)\
              .offset(skip)\
              .limit(limit)\
              .all()

    print("Books returned:", len(books))

    return books

@app.post("/books/bulk")
def create_books(
    books: List[schemas.BookCreate],
    db: Session = Depends(get_db)
):
    new_books = []

    for book in books:
        db_book = models.Book(
            title=book.title,
            author=book.author,
            category=book.category,
            available_copies=book.available_copies
        )
        db.add(db_book)
        new_books.append(db_book)

    db.commit()

    return {
        "message": f"{len(new_books)} books added successfully"
    }                                                