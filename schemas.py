from pydantic import BaseModel

class BookCreate(BaseModel):
    title: str
    author: str
    category: str
    available_copies: int

class BookResponse(BookCreate):
    id: int

    class Config:
        from_attributes = True

class MemberCreate(BaseModel):
    name: str
    email: str


class MemberResponse(MemberCreate):
    id: int

    class Config:
        from_attributes = True    

class IssueBookCreate(BaseModel):
    book_id: int
    member_id: int            