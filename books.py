from fastapi import Body, FastAPI

app = FastAPI()


BOOKS = [
    {'title': 'Title One', 'author': 'Author One', 'category': 'science',},
    {'title': 'Title Two', 'author': 'Author Two', 'category': 'science',},
    {'title': 'Title Three', 'author': 'Author Three', 'category': 'history',},
    {'title': 'Title four', 'author': 'Author Four', 'category': 'math',},
    {'title': 'Title Five', 'author': 'Author Five', 'category': 'math',},
    {'title': 'Title Six', 'author': 'Author Six', 'category': 'math',},
    {'title': 'Title Seven', 'author': 'Author Seven', 'category': 'english',}
]

# Get Method -> To fetch the result
@app.get("/books") # FastAPI will consider the below function as endpoint
async def read_all_books(): #Asyc is optional for the fastapi
    return BOOKS

# Path parameters
# @app.get("/books/mybook")
# async def read_all_books():
#     return {'book_title': 'My Favorite book!'}

# @app.get("/books/{dynamic_param}")
# async def read_all_books(dynamic_param: str):
#     return {'dynamic_param': dynamic_param}

@app.get("/books/{book_title}")
async def read_book(book_title: str):
    for book in BOOKS:
        if book.get('title').casefold() == book_title.casefold():
            return book


# @app.get("/books/")
# async def read_category_by_query(category: str):
#     books_to_return = []
#     for book in BOOKS:
#         if book.get('category').casefold() == category.casefold():
#             books_to_return.append(book)

#     return books_to_return 
        
@app.get("/books/{book_author}/")
async def read_author_category_by_query(book_author: str, category: str):
    books_to_return = []
    for book in BOOKS:
        if book.get('author').casefold() == book_author.casefold() and book.get('category').casefold() == category.casefold():
            books_to_return.append(book)
    
    return books_to_return


# Assignment Question
@app.get("/books/")
async def fetch_book_by_author(author: str):
    books_by_author = []
    for book in BOOKS:
        if book.get('author').casefold() == author.casefold():
            books_by_author.append(book)

    return books_by_author

# Get request don't have body
# We need to use doube quotation marks in body
@app.post("/books/create_book")
async def create_book(new_book=Body()):
    BOOKS.append(new_book)


# PUT Method -> used to update the data
@app.put("/books/update_book")
async def update_book(updated_book = Body()):
    for i in range(len(BOOKS)):
        if BOOKS[i].get('title').casefold() == updated_book.get('title').casefold():
            BOOKS[i] = updated_book
 

# Delete Method -> Used to delete the data
@app.delete("/books/delete_book/{book_title}")
async def delete_book(book_title: str):
    for i in range(len(BOOKS)):
        if BOOKS[i].get('title').casefold() == book_title.casefold():
            BOOKS.pop(i)
            break 
    
    return {"message": "Book Deleted Successfully"}

@app.delete("/books/delete_book/v2/")
async def delete_book(title: str):
    for i in range(len(BOOKS)):
        if BOOKS[i].get('title').casefold() == title.casefold():
            BOOKS.pop(i)
            break
    
    return {"message": "Book Deleted Successfully"}