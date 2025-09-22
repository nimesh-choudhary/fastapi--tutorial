from fastapi import FastAPI, Body
from pydantic import BaseModel, Field
from typing import Optional
app = FastAPI()


class Book:
    id: int
    title: str
    author: str
    description: str
    rating: str

    # Initializing the Constructor
    def __init__(self, id, title, author, description, rating):
        self.id = id
        self.title = title
        self.author = author
        self.description = description
        self.rating = rating
        

# Create a BookRequest pydantic model which validates the book if it matches then we'll use them in our application

class BookRequest(BaseModel):
    # id: Optional[int] = None
    id: Optional[int] = Field(description="Id is not needed on create", default=None)
    title: str = Field(min_length=3)
    author: str = Field(min_length=1)
    description: str = Field(min_length=1, max_length=100) # Description should not exceed more than 100
    rating: int = Field(gt=1, lt=6) # (1,6)
    
    model_config = {
        "json_schema_extra": {
            "example":{
                "title": "A new book",
                "author": "Codingwithroby",
                "description": "A new description of a book",
                "rating": 5
            }
        }
    }

BOOKS = [
    Book(1, 'Computer Science Pro', 'codingwithroby', 'A very nice book!', 5),
    Book(2, 'Be Fast with FastAPI', 'codingwithroby', 'A great book!', 5),
    Book(3, 'Master Endpoints', 'codingwithroby', 'A awesome book!', 5),
    Book(4, 'HP1', 'Author 1', 'Book Description', 2),
    Book(5, 'HP2', 'Author 2', 'Book Description', 3),
    Book(6, 'HP3', 'Author 3', 'Book Description', 1),
]


# Get Methods
@app.get("/books")
async def read_all_books():
    return BOOKS


@app.get("/books/{book_id}")
async def read_book(book_id: int):
    for book in BOOKS:
        if book.id == book_id:
            return book
        

@app.get("/books/")
async def read_book_by_rating(book_rating: int):
    books_to_return = []
    for book in BOOKS:
        if book.rating == book_rating:
            books_to_return.append(book)
    
    return books_to_return

# POST Method

# @app.post("/create-book")
# async def create_book(book_request = Body()): #Here we'll not directly pass the Body in Post Request
#     BOOKS.append(book_request)

@app.post("/create-book")
async def create_book(book_request: BookRequest):
    # print(type(book_request)) # Type of BookRequest but we want model should be of Book class
    new_book = Book(**book_request.model_dump()) # **book_request.dict() -> it's used for pydantic 1
    print(type(new_book)) # will return the type Book class
    BOOKS.append(find_book_id(new_book))



def find_book_id(book: Book):
    # if len(BOOKS) > 0:
    #     book.id = BOOKS[-1].id + 1
    # else:
    #     book.id = 1

    book.id = 1 if len(BOOKS) == 0 else BOOKS[-1].id + 1  # we can use ternary operator which will behave in same way
    return book

# Put Method

@app.put("/books/update_book")
async def update_book(book: BookRequest):
    for i in range(len(BOOKS)):
        if BOOKS[i].id == book.id:
            BOOKS[i] = book